from __init__ import create_app


def test_all_routes_return_200():
    app = create_app({"TESTING": True})
    client = app.test_client()

    for path in ("/", "/steamchests", "/myfilmsay", "/moviereviewers", "/otherprojects"):
        resp = client.get(path)
        assert resp.status_code == 200, f"Expected 200 for {path}, got {resp.status_code}"

    # Verify updated CV content and fixed contact links
    home_html = client.get("/").get_data(as_text=True)
    assert "krystian.puch01@gmail.com" in home_html
    assert "mailto:twojemail@example.com" not in home_html
    assert "tel:+48123456789" not in home_html
    assert "https://github.com/Krystian137/SteamChestPrices" in home_html
    assert "https://github.com/Krystian137/MyFilmSay-Cleaner" in home_html
    assert "UWSB Merito" in home_html
    assert "Google Data Analytics Professional Certificate" in home_html


def test_language_switch_to_polish():
    app = create_app({"TESTING": True})
    client = app.test_client()

    resp = client.get("/set_language/pl", follow_redirects=True)
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "Doświadczenie" in html or "Cześć!" in html
