from playwright.sync_api import Page, expect

# Tests for your routes go here

# === Example Code Below ===

"""
We can get an emoji from the /emoji page
"""
def test_get_emoji(page, test_web_address): # Note new parameters
    # We load a virtual browser and navigate to the /emoji page
    page.goto(f"http://{test_web_address}/emoji")

    # We look at the <strong> tag
    strong_tag = page.locator("strong")


    # We assert that it has the text ":)"
    expect(strong_tag).to_have_text(":)")

# === End Example Code ===

def test_get_albums(page):
    page.goto(f"http://localhost:5001/albums")
    p_tag = page.locator("p")
    expect(p_tag).to_have_count(4)


def test_get_album_link(page):
    page.goto(f"http://localhost:5001/albums")
    link_tag = page.locator("a")
    expect(link_tag).to_have_count(5)

def test_single_album(page):
    page.goto(f"http://localhost:5001/albums")
    page.click("text=Click to view album details!")
    p_tag = page.locator("p")

    expect(p_tag).to_have_text("Title: Pieces of a Man\nReleased: 1971\nClick to view album details!")

def test_get_artists(page):
    page.goto(f"http://localhost:5001/artists")
    p_tag = page.locator("p")
    expect(p_tag).to_have_count(5)

def test_get_artist_link(page):
    page.goto(f"http://localhost:5001/artists")
    link_tag = page.locator("a")
    expect(link_tag).to_have_count(5)

def test_single_artist(page):
    page.goto(f"http://localhost:5001/artists")
    page.click("text=Click to view artist details!")
    p_tag = page.locator("p")

    expect(p_tag).to_have_text("Name: Pixies\nGenre: Rock\nClick to view artist details!")