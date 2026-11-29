"""save_key.py: writes .env from a hidden prompt and never prints the key."""

import os
import stat

import save_key as sk

KEY = "FAKE-test-key-not-real-000000000000000"


def setup_repo(tmp_path, ignore=True):
    if ignore:
        (tmp_path / ".gitignore").write_text(".env\n")
    return tmp_path / ".env"


def test_saves_new_key_with_private_permissions(tmp_path, capsys):
    env = setup_repo(tmp_path)
    assert sk.main(["CRUX_API_KEY", "--env-file", str(env)], prompt=lambda _: KEY) == 0
    assert env.read_text() == f"CRUX_API_KEY={KEY}\n"
    if os.name == "posix":
        assert stat.S_IMODE(env.stat().st_mode) == 0o600
    assert KEY not in capsys.readouterr().out


def test_replaces_existing_value_and_keeps_others(tmp_path):
    env = setup_repo(tmp_path)
    env.write_text("# keys\nexport CRUX_API_KEY=old\nPSI_API_KEY=keep\n")
    sk.main(["CRUX_API_KEY", "--env-file", str(env)], prompt=lambda _: KEY)
    assert env.read_text() == f"# keys\nCRUX_API_KEY={KEY}\nPSI_API_KEY=keep\n"


def test_refuses_when_env_not_gitignored(tmp_path, capsys):
    env = setup_repo(tmp_path, ignore=False)
    assert sk.main(["CRUX_API_KEY", "--env-file", str(env)], prompt=lambda _: KEY) == 1
    assert not env.exists()
    assert "Stopping" in capsys.readouterr().out


def test_rejects_things_that_are_not_keys(tmp_path, capsys):
    env = setup_repo(tmp_path)
    for bad in ("", "my password", "short", "x" * 200):
        assert sk.main(["KG_API_KEY", "--env-file", str(env)], prompt=lambda _, b=bad: b) == 1
    assert not env.exists()
    assert "my password" not in capsys.readouterr().out


def test_repo_gitignore_covers_env():
    from conftest import ROOT

    assert sk.gitignored(ROOT)
