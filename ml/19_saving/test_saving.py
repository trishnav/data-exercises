import joblib
import pandas as pd
import pytest
import sklearn

from helpers import DATA, load

ex = load(__file__, "saving")
GOOD = {"past_bounces": 0, "bounced_last": 0, "bureau_score": 780, "emi_to_income": 0.15}
RISKY = {"past_bounces": 5, "bounced_last": 1, "bureau_score": 600, "emi_to_income": 0.6}


def emis():
    return pd.read_csv(DATA / "luit" / "emi_features.csv")


def test_q1_train_model():
    model = ex.train_model(emis())
    assert model is not None, "train_model() returned nothing. Replace `pass` with your code and return the fitted pipeline."
    assert list(getattr(model, "named_steps", [])) == ["simpleimputer", "standardscaler", "logisticregression"], \
        "Put all three steps in one pipeline with make_pipeline."
    risk = model.predict_proba(emis()[ex.FEATURES])[:, 1]
    assert 0.10 < risk.mean() < 0.15


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_save_pack(tmp_path):
    path = tmp_path / "model.joblib"
    model = ex.train_model(emis())
    ex.save_pack(model, path)
    assert path.exists(), "save_pack() did not write a file at the path it was given."
    pack = joblib.load(path)
    assert sorted(pack) == ["features", "model", "sklearn"]
    assert pack["features"] == ex.FEATURES and pack["sklearn"] == sklearn.__version__


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_same_predictions(tmp_path):
    path, rows = tmp_path / "model.joblib", emis()
    model = ex.train_model(rows)
    ex.save_pack(model, path)
    assert ex.same_predictions(model, path, rows) is True
    other = ex.train_model(rows.head(2000))
    assert ex.same_predictions(other, path, rows) is False, "Compare the predictions of the two models."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_version_warning():
    assert ex.version_warning({"sklearn": sklearn.__version__}) == "", "Same version: return an empty string."
    got = ex.version_warning({"sklearn": "0.1"})
    assert got == f"Saved with scikit-learn 0.1, but this is {sklearn.__version__}. Train the model again."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_find_problems():
    assert ex.find_problems(GOOD) == [], "Good values give an empty list."
    assert ex.find_problems({**GOOD, "bureau_score": None}) == [], "An unknown bureau score is allowed. The pipeline fills it."
    assert ex.find_problems({**GOOD, "bureau_score": 9000}) == ["bureau_score must be between 300 and 900"]
    assert ex.find_problems({**GOOD, "past_bounces": "two"}) == ["past_bounces must be a number"]
    assert ex.find_problems({**GOOD, "past_bounces": None}) == ["past_bounces must be a number"]
    bad = {"bounced_last": 3, "bureau_score": 700, "emi_to_income": 0.2}
    assert ex.find_problems(bad) == ["past_bounces is missing", "bounced_last must be between 0 and 1"], \
        "Return every problem, in the order of LIMITS."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_predict_risk(tmp_path):
    path = tmp_path / "model.joblib"
    ex.save_pack(ex.train_model(emis()), path)
    pack = joblib.load(path)
    low, high = ex.predict_risk(pack, GOOD), ex.predict_risk(pack, RISKY)
    assert low is not None, "predict_risk() returned nothing."
    assert 0 <= low < 0.2 < high <= 1
    mixed = dict(reversed(list(GOOD.items())))
    assert ex.predict_risk(pack, mixed) == low, "Put the columns in the order of pack['features']."
    assert 0 < ex.predict_risk(pack, {**GOOD, "bureau_score": None}) < 1
    with pytest.raises(ValueError, match="bureau_score must be between 300 and 900"):
        ex.predict_risk(pack, {**GOOD, "bureau_score": 9000})
