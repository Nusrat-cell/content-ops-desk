from datetime import date

from cod import clickup, pim, plan


def rec(sku):
    return {r["sku"]: r for r in pim.load("data/products.csv")}[sku]


def test_good_record_passes_amazon():
    assert pim.check(rec("DE-101"), "amazon") == []


def test_title_too_long_is_reported_with_numbers():
    p = pim.check(rec("DE-102"), "webshop")
    assert any("characters, limit 70" in x for x in p)


def test_missing_bullets_images_languages_material():
    p = pim.check(rec("DE-104"), "amazon")
    assert any("2 of 5 bullet" in x for x in p)
    assert any("3 of 7 images" in x for x in p)
    assert any("not translated: de, fr" in x for x in p)
    assert any("material missing" in x for x in p)


def test_platform_limits_differ():
    r = rec("DE-103")
    assert pim.check(r, "webshop") == []
    assert pim.check(r, "amazon") != []


def test_start_by_uses_lead_time():
    t = plan.load("data/tasks.csv")
    new = [x for x in t if x["sku"] == "DE-102" and x["platform"] == "amazon"][0]
    assert (new["due"] - new["start_by"]).days == 10


def test_late_start_found_and_done_ignored():
    t = plan.load("data/tasks.csv")
    late = {(x["sku"], x["platform"]) for x in plan.late_starts(t, date(2027, 1, 3))}
    assert ("DE-105", "amazon") in late
    assert ("DE-105", "webshop") not in late


def test_load_counts_week_of_start_not_due():
    t = plan.load("data/tasks.csv")
    w = plan.load_by_week(t)
    assert sum(w.values()) == 8  # done task left out


def test_overload_depends_on_people():
    t = plan.load("data/tasks.csv")
    assert plan.load_by_week(t)["2027-W01"] == 5
    assert plan.overloaded(t, 10) == {}
    assert plan.overloaded([dict(x, status="todo") for x in t] * 2, 1) != {}


def test_clickup_file_skips_done_and_lists_problems(tmp_path):
    out = tmp_path / "c.csv"
    clickup.export(plan.load("data/tasks.csv"), pim.load("data/products.csv"), out)
    text = out.read_text()
    assert "DE-105 webshop" not in text
    assert "not translated" in text
    assert text.splitlines()[0].startswith("Task Name")
