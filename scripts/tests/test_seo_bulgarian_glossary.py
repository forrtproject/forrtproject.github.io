import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_checks import bulgarian_glossary  # noqa: E402
from seo_checks._site import Site, page_from_html  # noqa: E402


def bulgarian_failures(pages):
    return bulgarian_glossary.check(Site("", pages))


class BulgarianGlossaryCheck(unittest.TestCase):
    def page(self, path, body):
        return page_from_html(body, path)

    def term(self, language="bg", heading='<h1>Термин <span lang=en>[Term]</span></h1>', links=""):
        metadata = {"@type":"DefinedTerm", "inLanguage":language,
                    "inDefinedTermSet":{"inLanguage":language}}
        return self.page("glossary/bulgarian/термин/index.html",
                         heading + '<script type="application/ld+json">' + json.dumps(metadata) + '</script>' + links)

    def test_correct_language_and_unquoted_span_pass(self):
        self.assertEqual(bulgarian_failures([self.term()]), [])

    def test_emphasized_statistic_in_english_suffix_passes(self):
        term = self.term(heading='<h1><em>p</em>-стойност <span lang=en>[<em>p</em>-value]</span></h1>')
        self.assertEqual(bulgarian_failures([term]), [])

    def test_english_structured_data_fails(self):
        self.assertIn("language is not bg", bulgarian_failures([self.term(language="en")])[0])

    def test_unmarked_english_heading_fails(self):
        self.assertIn("suffix lacks lang=en", bulgarian_failures([self.term(heading='<h1>Термин [Term]</h1>')])[0])

    def test_minified_missing_link_is_detected(self):
        term = self.term(links='<a href=https://forrt.org/glossary/english/missing/>Term</a>')
        self.assertIn("missing glossary link", bulgarian_failures([term])[0])

    def test_encoded_existing_route_and_alias_pass(self):
        target = self.term()
        target.path = "glossary/bulgarian/друг/index.html"
        alias = self.page("glossary/old_term/index.html", '<meta http-equiv=refresh content="0">')
        term = self.term(links='<a href=/glossary/bulgarian/%D0%B4%D1%80%D1%83%D0%B3/>Друг</a><a href=/glossary/old_term/>Old</a>')
        self.assertEqual(bulgarian_failures([term,target,alias]), [])

    def test_missing_defined_term_fails(self):
        page = self.page("glossary/bulgarian/термин/index.html", '<h1>Термин</h1>')
        self.assertIn("missing valid DefinedTerm", bulgarian_failures([page])[0])

    def test_invalid_or_unrelated_jsonld_does_not_replace_defined_term(self):
        for block in ('{broken', 'null', '[]', '{"@type":"WebPage"}'):
            with self.subTest(block=block):
                page = self.page("glossary/bulgarian/термин/index.html",
                                 '<script type="application/ld+json">'+block+'</script>')
                self.assertIn("missing valid DefinedTerm", bulgarian_failures([page])[0])

    def test_non_object_term_set_reports_failure_without_crashing(self):
        for value in (None, [], "bg", 42, True):
            with self.subTest(value=value):
                page = self.term()
                metadata = json.loads(page.jsonld[0])
                metadata["inDefinedTermSet"] = value
                page.jsonld = [json.dumps(metadata)]
                self.assertIn("inDefinedTermSet is not an object", bulgarian_failures([page])[0])

    def doors_term(self, heading):
        metadata = {"@type": "DefinedTerm", "inLanguage": "bg", "name": "*p*-стойност [p-value]",
                    "inDefinedTermSet": {"inLanguage": "bg"}}
        return self.page("glossary/bulgarian/p_стойност/index.html",
                         heading + '<script type="application/ld+json">' + json.dumps(metadata) + '</script>')

    def test_doors_heading_marks_english_line_without_brackets(self):
        term = self.doors_term('<h1><em>p</em>-стойност <bdi class="term-en" dir="ltr" lang="en"><em>p</em>-value</bdi></h1>')
        self.assertEqual(bulgarian_failures([term]), [])

    def test_doors_heading_without_lang_en_fails(self):
        term = self.doors_term('<h1><em>p</em>-стойност <bdi class="term-en" dir="ltr">p-value</bdi></h1>')
        self.assertIn("suffix lacks lang=en", bulgarian_failures([term])[0])

    def test_doors_heading_with_another_english_name_fails(self):
        term = self.doors_term('<h1><em>p</em>-стойност <bdi lang="en">p-hacking</bdi></h1>')
        self.assertIn("suffix lacks lang=en", bulgarian_failures([term])[0])

    def test_english_links_still_count_as_gloss_terms(self):
        page = page_from_html('<h1>Термин <bdi lang="en">Term</bdi></h1><a class="gloss-term" href="/glossary/english/x/">x</a>')
        self.assertEqual(page.gloss_terms, ["/glossary/english/x/"])
        self.assertEqual(page.anchors, ["/glossary/english/x/"])
        self.assertEqual(page.h1_english_texts, ["Term"])

    def test_landing_and_redirect_pages_do_not_need_defined_term(self):
        landing = self.page("glossary/bulgarian/index.html", '<h1>Речник</h1>')
        redirect = self.page("glossary/bulgarian/old/index.html", '<meta http-equiv=refresh content="0">')
        self.assertEqual(bulgarian_failures([landing,redirect]), [])


if __name__ == "__main__":
    unittest.main()
