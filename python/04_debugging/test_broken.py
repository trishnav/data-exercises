import pytest
from helpers import connect, load


def test_receipt():
    receipt = load(__file__, "receipt")
    assert receipt.receipt("Hiren Roy", 4910) == "Received ₹4910 from Hiren Roy"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_total_due():
    broken = load(__file__, "broken")
    assert broken.total_due([4910, 4910, 2000]) == 11820
    assert broken.total_due([]) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_loan_line():
    broken = load(__file__, "broken")
    assert broken.loan_line(18, 79000) == "Loan 18: ₹79000"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_customer_city():
    broken = load(__file__, "broken")
    assert broken.customer_city({"full_name": "Hiren Roy", "city": "Guwahati"}) == "Guwahati"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_average_amount():
    broken = load(__file__, "broken")
    assert broken.average_amount(["100", "200"]) == 150
    assert broken.average_amount(["239", "1,132.00", ""]) == 685.5


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_count_late():
    broken = load(__file__, "broken")
    assert broken.count_late([0, 12, 3]) == 2
    assert broken.count_late([5, 0, 0]) == 1
    assert broken.count_late([0, 0]) == 0
    assert broken.count_late([]) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_worst_branch():
    broken = load(__file__, "broken")
    assert broken.worst_branch({"Jorhat": 21.5, "Tezpur": 30.2, "Silchar": 18.9}) == "Tezpur"
    assert broken.worst_branch({"Jorhat": 31.5, "Tezpur": 30.2}) == "Jorhat"
    with connect() as con:
        real = dict(con.execute("""
            SELECT b.branch_name, 100.0 * SUM(e.paid_on > e.due_date) / COUNT(e.paid_on)
            FROM emis AS e
            JOIN loans AS l ON l.loan_id = e.loan_id
            JOIN branches AS b ON b.branch_id = l.branch_id
            GROUP BY b.branch_name
        """))
    assert broken.worst_branch(real) == max(real, key=real.get)
