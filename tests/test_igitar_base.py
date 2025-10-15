from igitar.base import Metadata, Syllable


def test_syllable_class():
    """Test the Syllable class"""
    # GIVEN: A syllable and a chord
    # WHEN: A Syllable object is created
    syll = Syllable('re', 'Am')

    # THEN: The object is correctly populated
    assert syll.syllable == 're'
    assert syll.chord == 'Am'


def test_syllable_class_no_chord():
    """Test the Syllable class when no chord is supplied"""
    # GIVEN: Just a syllable
    # WHEN: A Syllable object is created
    syll = Syllable('re')

    # THEN: The object is correctly populated
    assert syll.syllable == 're'
    assert syll.chord is None


def test_metadata_create():
    """Test creating a Metadata object"""
    # GIVEN: A Metadata class
    # WHEN: A Metadata object is created
    meta = Metadata()

    # THEN: There should be no directives
    assert meta._directives == {}
