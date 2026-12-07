import pytest
import dungeon

def test_lvl_up(monkeypatch):
    monkeypatch.setattr(dungeon, "xp", 12)
    monkeypatch.setattr(dungeon, "hero_lvl", 1)
    monkeypatch.setattr(dungeon, "strength", 5)
    monkeypatch.setattr(dungeon, "max_health", 10)
    monkeypatch.setattr(dungeon, "health", 10)

    dungeon.lvl_up()

    assert dungeon.hero_lvl == 2
    assert dungeon.strength == 7
    assert dungeon.max_health == 15
    assert dungeon.health == 15
    assert dungeon.xp == 2

def test_multiple_lvl_ups(monkeypatch):
    monkeypatch.setattr(dungeon, "xp", 100)
    monkeypatch.setattr(dungeon, "hero_lvl", 1)
    monkeypatch.setattr(dungeon, "strength", 5)
    monkeypatch.setattr(dungeon, "max_health", 10)
    monkeypatch.setattr(dungeon, "health", 10)

    dungeon.lvl_up()

    assert dungeon.hero_lvl == 11
    assert dungeon.strength == 25
    assert dungeon.max_health == 60
    assert dungeon.health == 60
    assert dungeon.xp == 0

def test_hero_attack():
    damage = 5
    defender_armour = 3
    assert dungeon.hero_attack(damage, defender_armour) >= 0

def test_hero_attack_armour_zero():
    damage = 5
    defender_armour = 200
    assert dungeon.hero_attack(damage, defender_armour) == 0

def test_monster_attack_failsafe_zero(monkeypatch):
    monkeypatch.setattr(dungeon, "health", 10)
    monkeypatch.setattr(dungeon, "max_health", 20)
    attack_power = 100
    defender_armour = 5

    dungeon.monster_attack(attack_power, defender_armour)
    
    assert dungeon.health == 0
