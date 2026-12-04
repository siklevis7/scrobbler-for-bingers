from bingers_scrobbler.parser import parse_filename


def test_episode():
    m = parse_filename("The.Office.US.S02E03.720p.WEB-DL.x264.mkv")
    assert m.kind == "episode"
    assert m.season == 2
    assert m.episodes == (3,)
    assert "office" in m.title.lower()


def test_multi_episode():
    m = parse_filename("Breaking.Bad.S01E01E02.1080p.mkv")
    assert m.kind == "episode"
    assert m.episodes == (1, 2)


def test_episode_from_path_folder():
    m = parse_filename(r"D:\TV\Severance\Season 1\Severance - 1x04 - The You You Are.mkv")
    assert m.kind == "episode"
    assert (m.season, m.episodes) == (1, (4,))


def test_movie_with_year():
    m = parse_filename("Inception.2010.1080p.BluRay.x264.mkv")
    assert m.kind == "movie"
    assert m.title == "Inception"
    assert m.year == 2010


def test_movie_sequel_keeps_part():
    assert parse_filename("Dune.Part.Two.2024.2160p.mkv").title == "Dune Part 2"
    assert parse_filename("Kill.Bill.Vol.2.2004.mkv").title == "Kill Bill Vol 2"


def test_label():
    m = parse_filename("Dark.S03E08.mkv")
    assert m.label() == "Dark S03E08"


def test_garbage():
    assert parse_filename("") is None


def test_generic_folders_are_not_show_names():
    # From a real log: "Downloads/S01E05.mkv" became a show called "Downloads", which then
    # matched "The Download (2020)" and marked the wrong show.
    for path in (
        r"C:\Users\HP\Downloads\S01E05.mkv",
        r"C:\Users\HP\Downloads\E07.mkv",
        r"C:\Users\HP\Videos\S02E03.mkv",
        r"C:\Users\HP\Desktop\Ep 3.mp4",
        r"C:\Users\HP\S01E05.mkv",
        r"D:\TV\Season 1\S01E05.mkv",
        "C:/Users/HP/Downloads/Season 2/S02E01.mkv",
    ):
        assert parse_filename(path) is None, path


def test_show_folder_inside_a_generic_folder_still_counts():
    m = parse_filename(r"C:\Users\HP\Downloads\Ozark\S04E13.mkv")
    assert (m.title, m.season, m.episodes) == ("Ozark", 4, (13,))
    m = parse_filename(r"D:\Shows\Dark\Season 1\S01E01.mkv")
    assert (m.title, m.season, m.episodes) == ("Dark", 1, (1,))
    m = parse_filename(r"C:\Users\HP\Downloads\The.Outsider.2020.S01E02.mkv")
    assert (m.title, m.year, m.episodes) == ("The Outsider", 2020, (2,))
