"""Unit tests for scripts/check_content_rules.py."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_content_rules import (
    COMMENT_MARKER,
    DoiViolation,
    check_images,
    extract_publisher_doi,
    find_publisher_doi_in_diff,
    find_generated,
    format_comment,
    generated_source,
    is_checked_content_path,
)

SCRIPT = Path(__file__).resolve().parents[1] / "check_content_rules.py"


class TestExtractPublisherDoi(unittest.TestCase):
    def test_flags_common_publisher_doi_paths(self):
        cases = [
            ("https://www.science.org/doi/abs/10.1126/science.1121629", "10.1126/science.1121629"),
            ("https://www.pnas.org/doi/full/10.1073/pnas.1208724109", "10.1073/pnas.1208724109"),
            ("https://journals.sagepub.com/doi/10.1177/1745691620927709", "10.1177/1745691620927709"),
            ("https://econtent.hogrefe.com/doi/10.1027/1864-9335/a000180#c19", "10.1027/1864-9335/a000180"),
            ("https://pubs.asha.org/doi/10.1044/2016_JSLHR-L-15-0440?rfr_dat=x", "10.1044/2016_JSLHR-L-15-0440"),
            ("https://www.medrxiv.org/content/10.1101/2022.12.15.22283474v1#p-5", "10.1101/2022.12.15.22283474"),
            ("https://www.biorxiv.org/content/10.1101/2020.08.13.249847v2.full", "10.1101/2020.08.13.249847"),
            ("https://www.biorxiv.org/content/10.1101/2020.08.13.249847v2.full-text", "10.1101/2020.08.13.249847"),
            ("https://www.scienceopen.com/hosted-document?doi=10.13169/intljofdissocjus.5.3.0002", "10.13169/intljofdissocjus.5.3.0002"),
        ]
        for url, expected in cases:
            with self.subTest(url=url):
                self.assertEqual(extract_publisher_doi(url), expected)

    def test_handles_malformed_ipv6_url_without_raising(self):
        self.assertIsNone(extract_publisher_doi("https://[unclosed/doi/10.1234/abc"))

    def test_preserves_balanced_parens_and_strips_markdown_closer(self):
        self.assertEqual(
            extract_publisher_doi("https://example.org/doi/10.1016/0277-9536(95)00127-S)"),
            "10.1016/0277-9536(95)00127-S",
        )
        self.assertEqual(
            extract_publisher_doi("https://www.science.org/doi/10.1126/science.aac4716)."),
            "10.1126/science.aac4716",
        )

    def test_allows_canonical_doi_and_wayback_and_regular_urls(self):
        allowed = [
            "https://doi.org/10.1126/science.aac4716",
            "https://dx.doi.org/10.1037/a0021524",
            "https://web.archive.org/web/20250101000000/https://www.science.org/doi/10.1126/science.aac4716",
            "https://www.pnas.org/content/115/11/2600",
            "https://forrt.org/reversals/",
        ]
        for url in allowed:
            with self.subTest(url=url):
                self.assertIsNone(extract_publisher_doi(url))


class TestFindPublisherDoiInDiff(unittest.TestCase):
    def test_only_flags_added_lines_in_hand_maintained_content(self):
        diff = "\n".join([
            "diff --git a/content/reversals/reversals.md b/content/reversals/reversals.md",
            "--- a/content/reversals/reversals.md",
            "+++ b/content/reversals/reversals.md",
            "@@ -10,2 +10,4 @@",
            "-Old [paper](https://www.science.org/doi/10.1126/science.old1)",
            "+New [good](https://doi.org/10.1126/science.old1)",
            "+++ https://www.science.org/doi/10.1126/science.111",
            "+Bad [paper](https://www.pnas.org/doi/full/10.1073/pnas.1208724109).",
            "diff --git a/content/curated_resources/foo.md b/content/curated_resources/foo.md",
            "--- a/content/curated_resources/foo.md",
            "+++ b/content/curated_resources/foo.md",
            "@@ -1,0 +1,1 @@",
            "+https://www.pnas.org/doi/10.1073/pnas.1618569114",
            "diff --git a/scripts/tests/example.py b/scripts/tests/example.py",
            "--- a/scripts/tests/example.py",
            "+++ b/scripts/tests/example.py",
            "@@ -1,0 +1,1 @@",
            "+https://www.science.org/doi/10.1126/science.1121629",
        ])
        violations = find_publisher_doi_in_diff(diff)
        self.assertEqual(
            violations,
            [
                DoiViolation(
                    path="content/reversals/reversals.md",
                    line=11,
                    url="https://www.science.org/doi/10.1126/science.111",
                    doi="10.1126/science.111",
                ),
                DoiViolation(
                    path="content/reversals/reversals.md",
                    line=12,
                    url="https://www.pnas.org/doi/full/10.1073/pnas.1208724109",
                    doi="10.1073/pnas.1208724109",
                ),
            ],
        )

    def test_path_filtering(self):
        self.assertTrue(is_checked_content_path("content/reversals/reversals.md"))
        self.assertTrue(is_checked_content_path("content/pedagogies/001/index.md"))
        self.assertFalse(is_checked_content_path("content/glossary/english/open_data.md"))
        self.assertFalse(is_checked_content_path("content/curated_resources/item.md"))
        self.assertFalse(is_checked_content_path("content/summaries/foo.md"))
        self.assertFalse(is_checked_content_path("data/disciplines.json"))


class TestCheckImagesAndFormatting(unittest.TestCase):
    def test_check_images_honors_ignore_list_and_skips_urls(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content").mkdir()
            (root / "content/page.md").write_text(
                "![ok](https://example.com/pic.png)\n![bad](images/local.jpg)\n![ign](ignored.png)\n",
                encoding="utf-8",
            )
            imgs, refs = check_images(
                [("A", "static/img/foo.png"), ("A", "static/img/ignored.png"), ("M", "content/page.md")],
                repo_root=root,
                ignore_list={"static/img/ignored.png", "ignored.png"},
            )
            self.assertEqual(imgs, ["static/img/foo.png"])
            self.assertEqual(refs, ["content/page.md: images/local.jpg"])

    def test_check_images_leaves_generated_and_third_party_images_alone(self):
        changed = [("A", "content/post/2026-01-news/featured.jpg"), ("M", "content/contributor-analysis/roles-plot-1.png"),
                   ("A", "static/lib/viewer/texture.jpg"), ("A", "content/awards/photo.jpg")]
        imgs, refs = check_images(changed, ignore_list=set())
        self.assertEqual((imgs, refs), (["content/awards/photo.jpg"], []))

    def test_format_comment_clean_and_failing(self):
        ok = format_comment([], [], [])
        self.assertIn(COMMENT_MARKER, ok)
        self.assertIn("All content rules passed", ok)

        bad = format_comment(
            ["static/img/foo.png"],
            [],
            [DoiViolation("content/a.md", 42, "https://www.pnas.org/doi/10.1073/pnas.1", "10.1073/pnas.1")],
        )
        self.assertIn(COMMENT_MARKER, bad)
        self.assertIn("`content/a.md:42`", bad)
        self.assertIn("`https://doi.org/10.1073/pnas.1`", bad)
        self.assertIn("static/img/foo.png", bad)


class TestGeneratedFiles(unittest.TestCase):
    def test_flags_generator_outputs_with_their_source(self):
        cases = {
            "content/glossary/english/abstract_bias.md": "regenerate_glossary",
            "content/glossary/bulgarian/term.md": "Glossary Google Sheet",
            "content/glossary/_glossaries.json": "Glossary Google Sheet",
            "content/glossary/apa_lookup.json": "Glossary BibTeX Google Doc",
            "content/glossary/references/index.md": "Glossary BibTeX Google Doc",
            "content/curated_resources/some-resource.md": "content/resources/resource.py",
            "content/post/2026-01-newsletter/index.md": "create_announcements.R",
            "content/post/2026-01-newsletter/featured.webp": "create_announcements.R",
            "content/contributors/tenzing.md": "tenzing.py",
            "scripts/forrt_contribs/contributors_cache.csv": "tenzing.py",
            "content/contributor-analysis/index.md": "R Markdown",
            "content/contributor-analysis/roles-plot-1.png": "R Markdown",
            "static/partials/network-graph.html": "R Markdown",
            "data/community_map.json": "build_community_map.py",
            "scripts/forrt_contribs/community_map_cache.json": "build_community_map.py",
            "data/scholar_citations.json": "google_scholar.py",
            "content/publications/citation_chart.webp": "google_scholar.py",
            "data/featured_resources.json": "build_featured_data.py",
            "data/pub_cards.json": "build_featured_data.py",
            "data/filter_tags.json": "build_featured_data.py",
            "data/get_involved_projects.json": "build_get_involved.py",
            "data/open_research_games.json": "build_games_portal.py",
            "data/lesson_activities.json": "build_lesson_activities.py",
            "data/newsletters.json": "sync_newsletters.py",
            "static/newsletters/2024-05/index.html": "sync_newsletters.py",
            "static/newsletters/images/header.webp": "sync_newsletters.py",
            "data/citation_oa.json": "enrich_citation_oa.py",
            "data/ga_data.json": "download_ga_data.py",
            "data/summaries.json": "content/summaries/summaries.py",
            "data/clusters_v4.json": "parse_clusters_to_sheet.py",
            "content/clusters/cluster-11/index.md": "generate_cluster_pages.py",
            "data/disciplines.json": "parse_disciplines_to_json.py",
            "data/disciplines_citation.json": "build_disciplines_citation.py",
            "content/about/steering-committee/index.md": "generate_sc_profiles.py",
            "static/data/fred_citation.txt": "update_fred_citation.py",
            "static/data/nowherelab_members.json": "build_nowherelab_map.py",
            "assets/gforms/1FAIpQLSckPkeCR6.json": "build_google_forms.py",
            "assets/css/icons.css": "build_fonts.py",
        }
        for path, expected in cases.items():
            with self.subTest(path=path):
                self.assertIn(expected, generated_source(path) or "")

    def test_leaves_hand_maintained_files_alone(self):
        for path in (
            "content/glossary/_index.md",
            "content/glossary/english/_index.md",
            "content/glossary/_renamed_terms.json",
            "content/glossary/_create_glossaries.py",
            "content/glossary/_build_references.py",
            "content/curated_resources/_index.md",
            "content/post/_index.md",
            "content/contributor-analysis/index.Rmd",
            "content/contributor-analysis/network-graph.Rmd",
            "content/clusters/_index.md",
            "content/clusters/FORRT_Clusters.webp",
            "content/replication-hub/flora/_index.md",
            "content/summaries/_index.md",
            "content/summaries/summaries.py",
            "content/disciplines/_index.md",
            "data/lesson_plans.json",
            "data/partners.json",
            "data/publications.yaml",
            "data/assets.toml",
            "data/external_sitemap.yaml",
            "data/glossary_languages.yaml",
            "data/page_sharer.toml",
            "data/themes/forrt.toml",
            "data/fonts/forrt.toml",
            "static/data/open_research_games.json",
            "assets/css/main.css",
            "scripts/get_involved/projects.csv",
        ):
            with self.subTest(path=path):
                self.assertIsNone(generated_source(path))

    def test_comment_groups_paths_by_source(self):
        terms = [f"content/glossary/english/term_{i}.md" for i in range(5)]
        comment = format_comment([], [], [], find_generated(terms + ["data/ga_data.json", "README.md"]))
        self.assertIn("Generated files changed", comment)
        self.assertIn("`content/glossary/english/term_2.md` and 2 more: from the Glossary Google Sheet", comment)
        self.assertNotIn("term_3", comment)
        self.assertIn("- `data/ga_data.json`: from Google Analytics", comment)
        self.assertNotIn("README.md", comment)
        self.assertNotIn("All content rules passed", comment)

    def test_main_checks_the_merge_base_and_both_sides_of_a_rename(self):
        with tempfile.TemporaryDirectory(prefix="scratch-content-rules-") as directory:
            root = Path(directory)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

            def check():
                result = subprocess.run(
                    [sys.executable, SCRIPT, "--base", "base", "--github-output", ""],
                    cwd=root, capture_output=True, text=True, check=True,
                )
                return result.stdout

            git("init", "-b", "base")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.org")
            git("config", "commit.gpgsign", "false")
            path = "content/glossary/english/un terme é.md"
            (root / path).parent.mkdir(parents=True)
            (root / path).write_text("generated glossary term", encoding="utf-8")
            git("add", ".")
            git("commit", "-m", "initial")
            git("branch", "topic")
            (root / path).write_text("regenerated on the base branch", encoding="utf-8")
            git("commit", "-am", "regenerate on base")
            git("switch", "topic")
            self.assertIn("All content rules passed", check())
            git("mv", path, "manual.md")
            git("commit", "-m", "move the output")
            output = check()
            self.assertIn("Generated files changed", output)
            self.assertIn(f"`{path}`", output)


if __name__ == "__main__":
    unittest.main()
