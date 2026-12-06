from __future__ import annotations
from dataclasses import dataclass
import functools
from Options import Toggle, OptionSet
from typing import List, Dict, Set
from ..enums import KeymastersKeepGamePlatforms
from ..game import Game
from ..game_objective_template import GameObjectiveTemplate

@dataclass
class DragonFableArchipelagoOptions:
    dragonfable_is_seasonal_event_enabled: SeasonalEventEnabled
    dragonfable_own_dragon_amulet: OwnDragonAmulet

class DragonfableGame(Game):
    name = "DragonFable"
    platform = KeymastersKeepGamePlatforms.PC
    platforms_other = [
        KeymastersKeepGamePlatforms.AND
    ]
    is_adult_only_or_unrated = False
    options_cls = DragonFableArchipelagoOptions

    #Game Objectives
    def game_objective_templates(self) -> List[GameObjectiveTemplate]:
        templates: List[GameObjectiveTemplate] = [
            GameObjectiveTemplate(
                label = "Complete COUNT Random Quest(s) from NPC",
                data = {
                    "NPC": (self.npc, 1),
                    "COUNT": (self.count, 1),
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 4,
            ),
            GameObjectiveTemplate(
                label = "Complete any Quest in AREA",
                data = {
                    "AREA": (self.areas, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 4,
            ),
            GameObjectiveTemplate(
                label = "Complete any bounty in the Bandit Camp Dungeon",
                data = {

                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 3,
            ),
            GameObjectiveTemplate(
                label = "Complete a Bounty for BOUNTY in the Bandit Camp Dungeon",
                data = {
                    "BOUNTY": (self.bounty, 1),
                },
                is_time_consuming = True,
                is_difficult = False,
                weight = 3,
            ),
            GameObjectiveTemplate(
                label = "Complete DUNGEON dungeon",
                data = {
                    "DUNGEON": (self.dungeons, 1)
                },
                is_time_consuming = False,
                is_difficult = False,
                weight = 4,
            ),
            GameObjectiveTemplate(
                label = "Complete LONGDUNGEON",
                data = {
                    "LONGDUNGEON": (self.long_dungeon, 1)
                },
                is_time_consuming = True,
                is_difficult = False,
                weight = 2,
            ),   
        ]
        if self.seasonal_event_enabled:
            templates.append(
                GameObjectiveTemplate(
                    label = "Complete a Seasonal Event Activity",
                    data = {

                    },
                    is_time_consuming = False,
                    is_difficult = False,
                    weight = 3,
                )
            )

        return templates
    @property
    def seasonal_event_enabled(self) -> bool:
        return bool(self.archipelago_options.dragonfable_is_seasonal_event_enabled.value)

    #Game Constraints
    def optional_game_constraint_templates(self) -> List[GameObjectiveTemplate]:
        templates: List[GameObjectiveTemplate] = [
            GameObjectiveTemplate(
                label = "Complete as a CLASS",
                data = {
                    "CLASS": (self.all_classes, 1)
                }
            ),
            GameObjectiveTemplate(
                label = "Complete WITHOUT any armour",
                data = dict()
            ),
            GameObjectiveTemplate(
                label = "Complete only using your base weapon",
                data = dict()
            ),
        ]
        if self.include_dragon_amulet:
            templates.append(
                GameObjectiveTemplate(
                    label = "Complete with COMPANION",
                    data = {
                    "COMPANION": (self.companions, 1)
                    }
                )
            )
            templates.append(
                GameObjectiveTemplate(
                    label = "Complete WITHOUT your Dragon",
                    data = dict()
                )
            )

        return templates
    @property
    def own_dragon_amulet(self) -> bool:
        return bool(self.archipelago_options.dragonfable_own_dragon_amulet.value)

    @property
    def include_dragon_amulet(self) -> bool:
        return self.own_dragon_amulet

    #Methods to return lists of game elements for objectives and constraints

    
    #Numbers for COUNT
    @staticmethod
    def count() -> list[str]:
        return[
            "1",
            "2",
            "3",
            "4",
            "5",
        ]
    
    #List of NPCs that offer Random Quests
    @staticmethod
    def npc() -> list[str]:
        return [
        "Artix",
        "Aquella",
        "Galanoth",
        "Thyton",
        "Rhubarb",
        "Zhoom",
        "Yix",
        "Tomix",
        "Yolande",
        "True Mortal",
        ]
    
    #List of Areas that offer Quests
    @functools.cached_property
    def area(self) -> list[str]:
        return [
        "Oaklore",
        "Falconreach",
        "Surewould Forest",
        "Amityvale",
        "The Necropolis",
        "The Sandsea",
        "Osprey Cove",
        "Shadow of the Wind",
        "Aika Village",
        "Willowshire",
        "Warlic's Tent",
        "The Locker",
        "Popsprocket",
        "Sunbreeze Grove",
        "Altrea"
        ]
    @functools.cached_property
    def Dragon_area(self) -> list[str]:
        return [
            "Dragsvard",
        ]
    @property
    def include_dragon_areas(self) -> bool:
        return bool(self.archipelago_options.dragonfable_own_dragon_amulet.value)

    def areas(self) -> List[str]:
        areas: List[str] = self.area[:]
        if self.include_dragon_areas:
            areas.extend(self.Dragon_area[:])
        return sorted(areas)

    
    #List of Dungeons found in the world
    @functools.cached_property
    def dungeon(self) -> list[str]:
        return [
        "Swordhaven Sewers",
        "Warlic Tent - Fire Elementals Cave",
        "Warlic Tent - Earth Elementals Cave",
        "Warlic Tent - Enchanted Grove",
        "Warlic Tent - Water Elementals Waterfall",
        "Surewould Forest - Waterfall Dungeon",
        "Surewould Forest - Bandit Camp",
        "Surewould Forest - Forrest Path",
        "Surewould Forest - Sneevil Box Fort",
        "Surewould Forest - Mill",
        "Braughlmurk Cape - Braughlmurk Tower",
        "Braughlmurk Cape - Braughlmurk Crypt",
        "Oaklore Keep - Return to the Intro",
        "Oaklore Keep - Oaklore Forest",
        "Amityvale - Pumpkin Patch",
        "Amityvale - Haunted Hedgemaze",
        "Amityvale - Well",
        "Amityvale - Haunted House",
        "Amityvale - Crystal Clear Lake",
        "Amityvale - Yaga Stone Circle",
        "Amityvale - The Vampire Tower"        
        ]
    @functools.cached_property
    def DA_dungeon(self) -> list[str]:
            return[
                "Warlic Tent - Floating Island Cave",
                "Surewould Forest - Barrier Cave",
                "Falconreach Cliff Portal - The Frozen Cave",
                "Falconreach Cliff Portal - The Pyramid",
        ]
    @property
    def include_dragon_dungeons(self) -> bool:
        return bool(self.archipelago_options.dragonfable_own_dragon_amulet.value)
    
    def dungeons(self) -> List[str]:
        dungeons: List[str] = self.dungeon[:]
        if self.include_dragon_dungeons:
            dungeons.extend(self.DA_dungeon[:])
        return sorted(dungeons)
    
    #List of Long Dungeons found in the world
    @staticmethod
    def long_dungeon() -> list[str]:
        return [
        "Braughlmurk Cape -  Brauglmurk Battlefield",
        "Riverine Keep - 100 Room Dungeon",
        "The Ruins of Sil",
        "Lymcrest - The Lymcrest Labyrinth",
        "The Doomwood - Red Riding Hood Forest"
        ]
    
    #List of Book 1 & 2 Classes
    @functools.cached_property
    def classes(self) -> list[str]:
        return [
            "Base Class",
            "DragonSlayer",
            "Pirate",
            "Ninja",
            "Ranger",
            "Technomancer",
            "Paladin",
            "Necromancer",
            "DeathKnight",
            "SoulWeaver",
        ]
    @functools.cached_property
    def DA_classes(self) -> list[str]:
        return[
            "Dragon Base Class",
            "Altrean Base Class",
            "DragonLord",
        ]
    @property
    def include_dragon_classes(self) -> bool:
        return bool(self.archipelago_options.dragonfable_own_dragon_amulet.value)

    def all_classes(self) -> List[str]:
        all_classes: List[str] = self.classes[:]
        if self.include_dragon_classes:
            all_classes.extend(self.DA_classes[:])
        return sorted(all_classes)

    @staticmethod
    def companions() -> list[str]:
        return [
            "Rolith",
            "Robina",
            "Valencia",
            "Artix",
            "Vayle",
            "Sir Ano",
            "Zhoom",
            "Galanoth",
            "Tomix",
            "Riadne",
            "Aegis",
            "Ash",
            "Twilly",
            "Zorbak"
        ]
    @staticmethod
    def bounty() -> list[str]:
        return [
            "Darcar",
            "Hyest",
            "Stounn",
            "Stradar",
            "Awper Harty",
            "Vaz Striker",
        ]


class OwnDragonAmulet(Toggle):
     """
     Indicates whether you own a Dragon Amulet
     """
     display_name = "Own Dragon Amulet"
class SeasonalEventEnabled(Toggle):
    """
    Indicates whether a Seasonal Event is currently active
    """
    display_name = "Seasonal Event Active"