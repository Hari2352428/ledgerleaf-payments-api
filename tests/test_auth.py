from faker import Faker

from app.auth import hash_password, matches


def test_password_round_trip():
    word = Faker().password()
    assert matches(word, hash_password(word))
