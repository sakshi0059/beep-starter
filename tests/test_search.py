from jobfeed.feed import load, search, fresher_feed

JOBS = load()


def test_default_is_fresher_only_newest_first():
    r = search(JOBS)
    assert r and all(j["experience"] for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)
    assert len(r) == len(fresher_feed(JOBS))


def test_city_and_role_filters_ignore_case():
    r = search(JOBS, city="pune", role_contains="ANALYST")
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in r)
    assert search(JOBS, city="bangalore") == search(JOBS, city="Bengaluru")


def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))


def test_no_matches_and_empty_filters():
    assert search(JOBS, city="Atlantis") == []
    assert search(JOBS, city="", role_contains=None) == search(JOBS)
