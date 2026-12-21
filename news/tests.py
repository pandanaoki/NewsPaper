from django.test import SimpleTestCase

from .templatetags.custom_filters import censor


class CensorFilterTests(SimpleTestCase):

    def test_lowercase_word(self):
        self.assertEqual(
            censor('редиска'),
            'р******'
        )

    def test_uppercase_first_letter(self):
        self.assertEqual(
            censor('Редиска'),
            'Р******'
        )

    def test_multiple_bad_words(self):
        self.assertEqual(
            censor('Редиска, дурак и Болван!'),
            'Р******, д**** и Б*****!'
        )

    def test_punctuation(self):
        self.assertEqual(
            censor('Нехороший человек — редиска!'),
            'Нехороший человек — р******!'
        )

    def test_clean_text(self):
        self.assertEqual(
            censor('Хороший человек'),
            'Хороший человек'
        )

    def test_partial_word(self):
        self.assertEqual(
            censor('редисками'),
            'редисками'
        )

    def test_empty_string(self):
        self.assertEqual(censor(''), '')

    def test_integer_type(self):
        with self.assertRaises(TypeError):
            censor(123)

    def test_none_type(self):
        with self.assertRaises(TypeError):
            censor(None)

    def test_list_type(self):
        with self.assertRaises(TypeError):
            censor(['редиска', 'дурак'])