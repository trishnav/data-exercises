import pytest
from helpers import load


def test_clean_name():
    values = load(__file__, "values")
    assert values.clean_name("  pallabi DEBBARMA ") == "Pallabi Debbarma"
    assert values.clean_name("Hiren Roy") == "Hiren Roy"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_to_rupees():
    values = load(__file__, "values")
    assert values.to_rupees("239") == 239.0
    assert values.to_rupees("₹1,132.00") == 1132.0
    assert values.to_rupees(" ₹ 26,000.50 ") == 26000.5
    assert isinstance(values.to_rupees("239"), float)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_show_rupees():
    values = load(__file__, "values")
    assert values.show_rupees(1132) == "₹1,132.00"
    assert values.show_rupees(16.5) == "₹16.50"
    assert values.show_rupees(0) == "₹0.00"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_clean_phone():
    values = load(__file__, "values")
    assert values.clean_phone("9864012345") == "9864012345"
    assert values.clean_phone("+91 98640-12345") == "9864012345"
    assert values.clean_phone(" 098640 12345 ") == "9864012345"
    assert values.clean_phone("98640") is None
    assert values.clean_phone("not given yet") is None
    assert values.clean_phone("") is None


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_score_band():
    values = load(__file__, "values")
    assert values.score_band(763) == "good"
    assert values.score_band(750) == "good"
    assert values.score_band(749) == "fair"
    assert values.score_band(650) == "fair"
    assert values.score_band(642) == "weak"
    assert values.score_band(None) == "no score"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_reminder():
    values = load(__file__, "values")
    assert values.reminder(" pallabi debbarma", 4910, 20) == "Pallabi Debbarma: ₹4,910.00 is 20 days late."
    assert values.reminder("Hiren Roy", 850, 1) == "Hiren Roy: ₹850.00 is 1 day late."
    assert values.reminder("Hiren Roy", 850, 0) == "Hiren Roy: nothing is due."
    assert values.reminder("Hiren Roy", 850, -3) == "Hiren Roy: nothing is due."
