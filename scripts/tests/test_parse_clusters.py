"""Regression tests for formatting quirks in the Clusters v4.1 Google Doc."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from parse_clusters_to_sheet import (
    Cluster,
    Publication,
    SubCluster,
    apply_lookup,
    build_export,
    extract_doi,
    format_authors,
    initials,
    keep_journal_capitals,
    build_publications,
    keep_doc_author,
    parse_cluster_11,
    parse_document,
    parse_subclusters_standard,
    tidy_lookup_citation,
)


class StandardSubClusters(unittest.TestCase):
    def names(self, lines, toc):
        return [s.name for s in parse_subclusters_standard(lines, 0, len(lines), toc, "Cluster")]

    def test_citation_ending_in_colon_is_not_a_heading(self):
        lines = [
            "Rights retention strategies",
            "To whom does the paper belong?",
            "* SPARC Europe - Rights Retention Helper:",
            "https://sparceurope.org/helper/",
        ]
        self.assertEqual(self.names(lines, ["Rights retention strategies"]), ["Rights retention strategies"])

    def test_description_citing_a_year_stays_the_description(self):
        heading = "Standards and guidelines for rigorous qualitative research"
        description = "It may be helpful to first read Clarke’s (2022) piece on reporting standards."
        lines = [
            heading,
            description,
            "* Braun, V., & Clarke, V. (2021). One size fits all?",
            "Clarke, V. (2022). Navigating the messy swamp. https://doi.org/10.1/x",
        ]
        [sub] = parse_subclusters_standard(lines, 0, len(lines), [heading], "Cluster")
        self.assertEqual(sub.description, description)
        self.assertEqual(len(sub.raw_citations), 1)

    def test_unbulleted_reference_under_a_heading_stays_a_reference(self):
        heading = "Standards"
        for reference in (
            "Clarke, V. (2022). Navigating the messy swamp. Qualitative Psychology.",
            "Open Science Collaboration. (2015). Estimating the reproducibility. Science.",
            "Jane Doe (2020, May). A talk. Conference.",
        ):
            lines = [heading, reference]
            [sub] = parse_subclusters_standard(lines, 0, len(lines), [heading], "Cluster")
            self.assertEqual((sub.description, len(sub.raw_citations)), ("", 1), reference)

    def test_comment_marker_before_indent_is_a_continuation(self):
        heading = "Questionable measurement practices (QMPs), validity & reliability issues."
        lines = [
            heading,
            "* Flake, J. K., & Fried, E. I. (2020). Measurement schmeasurement:",
            "[ai]        Questionable measurement practices and how to avoid them.",
        ]
        self.assertEqual(self.names(lines, [heading]), [heading])


class ClusterDescriptions(unittest.TestCase):
    def test_editors_note_above_description_heading_is_left_out(self):
        lines = [
            "Cluster 1: First",
            "Description",
            "First description.",
            "",
            "Cluster 10: Qualitative Research",
            "Invite review of: Booklet.pdf",
            "Description",
            "Qualitative research description.",
        ]
        clusters = parse_document(lines + ["Cluster 11: Research Integrity"])
        self.assertEqual(clusters[1].description, "Qualitative research description.")


class ClusterEleven(unittest.TestCase):
    def test_sub_clusters_follow_the_internal_toc_without_a_separator(self):
        lines = [
            "Cluster 11: Research Integrity",
            "Research Integrity Cluster",
            "Cluster Description",
            "Research Integrity encompasses standards.",
            "",
            "Research Integrity (RI) Cluster",
            "Cluster Description",
            "Sub-cluster 1: Principles",
            "Sub-cluster 2: Misconduct",
            "",
            "Sub-cluster 1: Principles",
            "Description: Core principles.",
            "Sub-cluster 2: Misconduct",
            "Description: Fabrication.",
        ]
        description, sub_clusters = parse_cluster_11(lines, 0, len(lines))
        self.assertEqual(description, "Research Integrity encompasses standards.")
        self.assertEqual([s.name for s in sub_clusters], ["Principles", "Misconduct"])
        self.assertEqual(sub_clusters[0].description, "Core principles.")


class Export(unittest.TestCase):
    def test_sub_clusters_sharing_a_name_keep_their_own_references(self):
        def cluster(number, name, citation):
            sub = SubCluster("Reflexivity", name, "", "", [citation])
            return Cluster(number, name, "", "", [sub])

        clusters = [cluster(3, "Three", "Doe, A. (2020). From three."), cluster(10, "Ten", "Roe, B. (2021). From ten.")]
        exported = build_export(clusters, build_publications(clusters))["clusters"]
        lists = [[p["apa"] for p in c["sub_clusters"][0]["publications"]] for c in exported]
        self.assertEqual(lists, [["Doe, A. (2020). From three."], ["Roe, B. (2021). From ten."]])


class LookupCitations(unittest.TestCase):
    def test_conference_title_cut_at_a_line_break_is_restored(self):
        apa = "Doe, A. (2018). Title. 22nd Conference on Electronic. https://doi.org/10.1/x"
        bibtex = "@inproceedings{d, booktitle={22nd Conference on Electronic\n\t\tPublishing}, year={2018}}"
        self.assertEqual(
            tidy_lookup_citation(apa, bibtex),
            "Doe, A. (2018). Title. 22nd Conference on Electronic Publishing. https://doi.org/10.1/x",
        )

    def test_complete_title_with_a_line_break_is_not_repeated(self):
        apa = "Doe, A. (2004). Title. The Handbook for the\n    Sciences, 1–2. https://doi.org/10.1/x"
        bibtex = "@incollection{d, booktitle={The Handbook for the\n    Sciences}, year={2004}}"
        self.assertEqual(
            tidy_lookup_citation(apa, bibtex),
            "Doe, A. (2004). Title. The Handbook for the Sciences, 1–2. https://doi.org/10.1/x",
        )

    def test_portico_is_removed(self):
        self.assertEqual(
            tidy_lookup_citation("Doe, A. (2014). Title. J, 14(3), 1–2. Portico. https://doi.org/10.1/x"),
            "Doe, A. (2014). Title. J, 14(3), 1–2. https://doi.org/10.1/x",
        )

    def test_capitalised_surnames_are_normalised(self):
        self.assertEqual(
            tidy_lookup_citation("PIÑEIRO, R., & ROSENBLATT, F. (2016). THE TITLE. https://doi.org/10.1/x"),
            "Piñeiro, R., & Rosenblatt, F. (2016). THE TITLE. https://doi.org/10.1/x",
        )

    def test_group_author_missing_from_lookup_is_kept_from_the_doc(self):
        self.assertEqual(
            keep_doc_author(
                "(2015). Estimating the reproducibility. Science, 349(6251). https://doi.org/10.1/x",
                "Open Science Collaboration. (2015). Estimating the reproducibility. https://doi.org/10.1/x",
            ),
            "Open Science Collaboration. (2015). Estimating the reproducibility. Science, 349(6251). https://doi.org/10.1/x",
        )

    def test_lookup_with_authors_is_unchanged(self):
        apa = "Doe, A. (2015). Title. https://doi.org/10.1/x"
        self.assertEqual(keep_doc_author(apa, "Roe, B. (2015). Title."), apa)

    def test_organisations_and_suffixes_keep_their_capitals(self):
        for apa in ("KNAW, NFU, & VSNU. (2018). Title.", "Boum II, Y., & Doe, A. (2021). Title."):
            self.assertEqual(tidy_lookup_citation(apa), apa)

    # doi.org's APA text and CSL-JSON records as returned on 8 December 2026

    def test_title_cased_ampersand_entity_is_decoded(self):
        apa = ("Wang, J., Halffman, W., & Horbach, S. P. J. M. (2025). The Journal Attention Cycle. "
               "Science, Technology, &Amp; Human Values, 51(1), 218–245. https://doi.org/10.1177/01622439251322530")
        self.assertEqual(tidy_lookup_citation(apa), apa.replace("&Amp;", "&"))

    def test_editors_from_doi_org_are_kept_when_the_record_has_no_authors(self):
        apa = "Leavy, P. (Ed.). (2014). The Oxford Handbook of Qualitative Research. https://doi.org/10.1/x"
        self.assertEqual(tidy_lookup_citation(apa, csl={"author": None, "container-title": None}), apa)

    def test_group_authors_are_kept_from_the_doc(self):
        cases = (
            # Open Science Collaboration comes back as an empty editor
            ("Open Science Collaboration. (2015). Estimating the reproducibility. https://doi.org/10.1126/science.aac4716",
             " (Ed.). (2015). Estimating the reproducibility. Science, 349(6251). https://doi.org/10.1126/science.aac4716",
             [{"name": "Open Science Collaboration"}],
             "Open Science Collaboration. (2015). Estimating the reproducibility. Science, 349(6251). "
             "https://doi.org/10.1126/science.aac4716"),
            # The National Academies record lists four committees; doi.org gives ', & .'
            ("National Academies of Sciences, Engineering, and Medicine. (2017). Fostering Integrity in Research. "
             "Washington, DC: National Academies Press. https://doi.org/10.17226/21896",
             ", & . (2017). Fostering Integrity in Research. https://doi.org/10.17226/21896",
             [{"name": "Committee on Responsible Science"}, {"name": "Policy and Global Affairs"},
              {"name": "National Academies of Sciences, Engineering, and Medicine"}],
             "National Academies of Sciences, Engineering, and Medicine. (2017). Fostering Integrity in Research. "
             "https://doi.org/10.17226/21896"),
        )
        for doc, looked_up, authors, expected in cases:
            pub = self.publication("10.1/x", doc)
            apply_lookup(pub, {"apa": looked_up, "csl": {"author": authors}})
            self.assertEqual((pub.apa_reference, pub.auto_ref), (expected, True))

    def test_author_list_is_rebuilt_from_the_record(self):
        apa = "Horbach, S. P. J. M. (., & Halffman, W. (. (2019). The extent. Research Policy, 48(2), 492–502."
        csl = {"author": [{"given": "S.P.J.M.(Serge)", "family": "Horbach"},
                          {"given": "W.(Willem)", "family": "Halffman"}]}
        self.assertEqual(tidy_lookup_citation(apa, csl=csl),
                         "Horbach, S. P. J. M., & Halffman, W. (2019). The extent. Research Policy, 48(2), 492–502.")

    def test_initials_follow_apa(self):
        for given, expected in {
            "W. ( Willem)": "W.", "S.P.J.M.(Serge)": "S. P. J. M.", "Clint\xa0D": "C. D.",
            "María de los Ángeles": "M. de los Á.", "ana": "ana", "Josep Ll.": "J. Ll.", "Jørgen Ø. -S.": "J. Ø.-S.", "Sa-kiera Tiarra": "S. T.", "Eric-Jan": "E.-J.", "IJsbrand Jan": "IJ. J.",
        }.items():
            self.assertEqual(initials(given), expected, given)

    def test_author_list_leaves_out_groups_and_shortens_after_twenty(self):
        people = [{"given": "Christopher", "family": "Chambers"},
                  {"name": "1 Cardiff University Brain Research Imaging Centre, School of Psychology"},
                  {"given": "Kerry", "family": "O'Brien"}]
        self.assertEqual(format_authors(people), "Chambers, C., & O’Brien, K.")
        many = [{"given": "A", "family": f"Author{i}"} for i in range(1, 23)] + [{"literal": "Kaylis Hase"}]
        self.assertEqual(format_authors(many),
                         ", ".join(f"Author{i}, A." for i in range(1, 20)) + ", … Kaylis Hase.")

    def test_formatter_slips_after_the_authors_are_repaired(self):
        cases = {
            "Doe, A. (2016). Promoting ‘Scientific Integrity’. J, 23(6).": "Doe, A. (2016). Promoting ‘Scientific Integrity.’ J, 23(6).",
            "Doe, A. (2022). Title. J, 27(1-2), 1–9.": "Doe, A. (2022). Title. J, 27(1–2), 1–9.",
            "Doe, A. (2016). The ASA statement on <i>p</i> -Values. J.": "Doe, A. (2016). The ASA statement on <i>p</i>-Values. J.",
            "Doe, A. (2013). Research in <scp>K</scp> enya. J.": "Doe, A. (2013). Research in <scp>K</scp>enya. J.",
            "Doe, A. (2022). Research Without Borders (, Ed.). SAGE.": "Doe, A. (2022). Research Without Borders. SAGE.",
            "Doe, A. (2019). Title [Dataset]. Zenodo.": "Doe, A. (2019). Title [Data set]. Zenodo.",
        }
        for apa, expected in cases.items():
            self.assertEqual(tidy_lookup_citation(apa), expected)

    def test_journal_acronyms_keep_their_capitals(self):
        for journal, looked_up, expected in (("PLOS ONE", "Plos One", "PLOS ONE"), ("JAMA", "Jama", "JAMA"),
                                             ("Theory Into Practice", "Theory into Practice", "Theory Into Practice"),
                                             (["LIBER QUARTERLY"], "Liber Quarterly", "Liber Quarterly")):
            apa = f"Doe, A. (2020). Title. {looked_up}, 1(2)."
            self.assertEqual(keep_journal_capitals(apa, journal), f"Doe, A. (2020). Title. {expected}, 1(2).")
        apa = ("Doe, A. (2015). Estimating the reproducibility of psychological science. Science, 349(6251). "
               "https://doi.org/10.1126/science.aac4716")
        self.assertEqual(keep_journal_capitals(apa, "Science"), apa)

    def test_editors_and_bracketed_group_names_are_kept(self):
        for apa in ("Doe, J. (Ed.). (2015). A handbook.", "Doe, J., & Roe, B. (Eds.). (2015). A handbook.",
                    "World Health Organization (WHO). (2020). A report."):
            self.assertEqual(tidy_lookup_citation(apa), apa)

    def test_lookup_still_broken_after_tidying_keeps_the_doc_text(self):
        cases = (
            ("Doe Lab website: https://doi.org/10.1/x", " (Ed.). (2020). Title. https://doi.org/10.1/x"),
            ("Doe, A. (2020). Title. https://doi.org/10.1/x", "Doe, A. (2020). Title &Hellip; and more. J."),
            ("Doe, A., & Roe, B. (2020). Title.", "Doe, A. (., & Roe, B. (2020). Title."),
        )
        for doc, broken in cases:
            pub = self.publication("10.1/x", doc)
            apply_lookup(pub, {"apa": broken})
            self.assertEqual((pub.apa_reference, pub.auto_ref), (doc, False), broken)

    def test_url_encoded_doi_is_decoded(self):
        self.assertEqual(extract_doi("Banerjee, A. (2009). Title. https://doi.org/10.4103%2F0972-6748.62274"),
                         "10.4103/0972-6748.62274")

    @staticmethod
    def publication(doi, apa):
        return Publication(cluster="C", sub_cluster="S", doi=doi, apa_reference=apa,
                           bibtex="", auto_ref=False, annotations="")


if __name__ == "__main__":
    unittest.main()
