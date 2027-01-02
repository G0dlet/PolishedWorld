"""
Command sets

All commands in the game must be grouped in a cmdset.  A given command
can be part of any number of cmdsets and cmdsets can be added/removed
and merged onto entities at runtime.

To create new commands to populate the cmdset, see
`commands/command.py`.

This module wraps the default command sets of Evennia; overloads them
to add/remove commands from the default lineup. You can create your
own cmdsets by inheriting from them or directly from `evennia.CmdSet`.

"""

from evennia import default_cmds
from evennia.contrib.grid import extended_room
from evennia.contrib.game_systems.crafting.crafting import CraftingCmdSet
from commands import character_commands
from commands.admin_commands import CmdAppearance, CmdWeather
from commands.world_commands import CmdRoomLook, CmdTime
from commands.grid_commands import GridCmdSet
from commands.direction_commands import DirectionCmdSet
from commands.consumption_commands import (
    CmdEat, CmdDrink, CmdEmpty, CmdPour, CmdRest, CmdSleep, CmdWake)
from commands.fire_commands import CmdBuildFire, CmdFeedFire
from commands.shelter_commands import CmdBuildLeanTo, CmdInvite, CmdPitchTent, CmdTakeDownTent
from commands.fishing_commands import CmdFish, CmdReel, CmdSlack, CmdStrike
from commands.foraging_commands import CmdForage, CmdRefill
from commands.hunting_commands import CmdHunt, CmdHarvest
from commands.healing_commands import CmdOperate, CmdTreat
from commands.repair_commands import CmdRepair
from commands.currency_commands import CmdWallet, CmdPay, CmdEconomy
from commands.work_commands import CmdWork
from commands.inventory_commands import CmdDrop, CmdGet, CmdGive, CmdInventory, CmdPut
from commands.gear_commands import CmdRemove, CmdUnwield, CmdWear, CmdWield
from commands.fight_commands import CmdAim, CmdAttack, CmdLoad, CmdShoot, CmdStop, CmdTactics
from commands.crafting_commands import (
    CmdCraftGated,
    CmdRecipes,
    CmdDisassemble,
    CmdInscribe,
    CmdScribe,
    CmdTeach,
    CmdLearn,
)
from world.barter import CmdPWTrade
from commands.names_commands import (
    CmdRecog,
    CmdForget,
    CmdIntroduce,
    CmdEmote,
    CmdSay,
    CmdPose,
    CmdWho,
    CmdCover,
    CmdUncover,
)
# Clothing commands. Verified: NOT re-exported from the package __init__, must
# come from the submodule. We cherry-pick individual commands rather than adding
# ClothedCharacterCmdSet, which subclasses Evennia's DEFAULT CharacterCmdSet
# (clothing.py:702) and would re-run a foreign at_cmdset_creation on top of ours.
# `cover` and `uncover` are the contrib's, subclassed in names_commands so the
# room panel follows a changed layer (Names NM-T17); `wear` and `remove` push
# from the garment's own methods (typeclasses/clothing.py), and are subclassed
# in gear_commands so that a body that sleeps or lies is refused (NI-T6).

class CharacterCmdSet(default_cmds.CharacterCmdSet):
    """
    The `CharacterCmdSet` contains general in-game commands like `look`,
    `get`, etc available on in-game Character objects. It is merged with
    the `AccountCmdSet` when an Account puppets a Character.
    """

    key = "DefaultCharacter"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
        # The builders' grid commands (XG-T2; XGD3): the xyzgrid contrib's
        # `teleport` and `open` keep the defaults' keys and replace them, so
        # they are added after super(); `map` is new; `goto` is left out.
        self.add(GridCmdSet)
        # A step with no exit says why (LSD7, QP22; Large Surfaces LS-T3):
        # one command to a direction, each answering only where the room has
        # no exit of its name, since an exit's set has priority 101. Keys and
        # aliases verified free in this set, the Account's and the Session's,
        # and barter's runtime set.
        self.add(DirectionCmdSet)
        self.add(character_commands.CmdStatus())
        self.add(character_commands.CmdStats())
        self.add(character_commands.CmdSkills())
        self.add(character_commands.CmdSheet())
        self.add(character_commands.CmdHero())   # Hero Points, HE3
        self.add(character_commands.CmdProgress())

        # Extended Room commands for seasonal/time-based room descriptions
        self.add(extended_room.ExtendedRoomCmdSet)
        # The project's `time` (W5.3) and `look` (W5.4) replace the
        # contrib's: added after ExtendedRoomCmdSet, so the later command
        # with the same key wins.
        self.add(CmdTime())
        self.add(CmdRoomLook())

        self.add(CmdWeather())
        # Names NM-T15: staff set the appearance facts (no free text).
        self.add(CmdAppearance())

        self.add(CmdEat())
        self.add(CmdDrink())
        self.add(CmdEmpty())
        self.add(CmdPour())
        self.add(CmdRest())
        # Sleep and Bedroll NI-T3
        self.add(CmdSleep())
        self.add(CmdWake())

        self.add(CmdForage())
        self.add(CmdRefill())
        # Food FO-T10: two keys of two words each. *build* begins one more,
        # the lean-to's (Shelter RO-T2), and *feed* no other.
        self.add(CmdBuildFire())
        self.add(CmdFeedFire())
        self.add(CmdBuildLeanTo())
        # The tent's (Shelter RO-T5).
        self.add(CmdPitchTent())
        self.add(CmdTakeDownTent())
        self.add(CmdInvite())
        self.add(CmdHunt())
        self.add(CmdHarvest())
        # Fishing FI-T14 to FI-T16: always there, and refuse with a reason (FID9).
        self.add(CmdFish())
        self.add(CmdStrike())
        self.add(CmdReel())
        self.add(CmdSlack())
        # Healing HL-T10: First Aid between players, and on oneself (HL8).
        self.add(CmdTreat())
        # Healing HL-T12b: surgery takes maimed away (HL9).
        self.add(CmdOperate())

        self.add(CraftingCmdSet)
        # CmdCraftGated (key="craft") is added AFTER CraftingCmdSet so it
        # overrides the contrib's stock CmdCraft in the merged set: an unknown
        # advanced recipe is rejected before ingredient search (Component B.2).
        # pre_craft (B.1) stays the authoritative backstop for craft() callers
        # that bypass this command (barter-craft, scripts).
        self.add(CmdCraftGated())
        # CmdRecipes (key="recipes", alias "recipe") -- discovery surface for
        # Stage 3 (Component C.1): solves that stock `craft` lists nothing.
        # Unique key/alias, so no collision with look/ExtendedRoomCmdSet
        # (the H7.3b lesson). Read-only; no state added.
        self.add(CmdRecipes())
        # CmdDisassemble (key="disassemble", alias "salvage") -- the first item
        # knowledge channel (Component E.2). Unique key/alias, no collision.
        # Reverse-engineers player-crafted goods (E.1 stamp); Craft-gated so it
        # doesn't undercut the paid scroll/teach channels.
        self.add(CmdDisassemble())
        # CmdInscribe (key="inscribe") -- the first *written* knowledge channel
        # (Component F.1). A master crafter writes a one-use recipe scroll another
        # player can `learn` from. Unique key -> no ExtendedRoomCmdSet clash.
        self.add(CmdInscribe())
        # CmdScribe (key="scribe") -- the *bulk* written channel (Component G.2):
        # a professional crafter binds several mastered recipes into a perishable
        # book others `learn ... from`. Unique key -> no ExtendedRoomCmdSet clash.
        self.add(CmdScribe())
        # CmdTeach (key="teach") -- the LIVE knowledge channel (Component H.1):
        # offer a mastered recipe to another player in the room; they accept with
        # `learn <recipe> from <teacher>`. Unique key -- verified against the
        # default CharacterCmdSet and every contrib cmdset we merge in.
        # Deliberately NOT keyed `accept`, but the reason is UX, not mechanics:
        # `learn` is the student's verb for every knowledge carrier (scroll, book,
        # teacher), so a second verb would split one concept across two keys.
        # The mechanical argument that used to stand here was wrong -- on a
        # priority tie the LATER-merged cmdset wins, so a global `accept` would
        # have lost to barter's CmdAccept *inside* a trade and worked outside it,
        # not erased it. See Evennia Reference §11.20 (Rev 15) and the
        # Recipe-Knowledge decomp Rev 11.
        self.add(CmdTeach())
        # CmdLearn (key="learn") -- closes the scroll channel (Component F.2):
        # study a scroll to gain its recipe permanently, consuming the scroll.
        # Extended to books in G.3 and to live teachers in H.1: `learn` is the
        # student's verb for every knowledge carrier, so the teach handshake needs
        # no new key at all.
        self.add(CmdLearn())
        self.add(CmdRepair())

        # Currency (Stage 4, Component B). Both keys verified free against the
        # default CharacterCmdSet and every contrib we merge, including barter's
        # runtime CmdsetTrade (decomposition section 5).
        # CmdWallet (key="wallet", alias "purse") -- read-only balance. "coins"
        # is deliberately NOT an alias: when CoinPile lands in Stage 5 it would
        # read as both a command and an object lying in the room.
        self.add(CmdWallet())
        # CmdPay (key="pay") -- the only player-facing way to move coin outside
        # a trade session. Same-room by design, not by omission (see the module
        # docstring). Deliberately NOT keyed on `give`, which the default cmdset
        # owns for objects: coin is an integer, not an object (S4-2), and must
        # not learn object verbs it cannot honour.
        self.add(CmdPay())
        # CmdEconomy (key="@economy") -- Developer-locked admin surface, and the
        # only production caller of the mint primitive (C.2). Note this is the
        # FIRST cmd:perm(Developer) command in the codebase: CmdWeather above is
        # perm(Builder), which is right for weather and wrong here. Builders
        # build rooms; they do not create money.
        self.add(CmdEconomy())
        # CmdWork (key="work") -- the temple faucet (Component D.1), the
        # cold-start answer for a player with nothing and no crypto. Key
        # verified free against the whole inventory: zero hits for `work` as a
        # key or alias anywhere in Evennia's default cmdsets, in any contrib we
        # merge, or in our own commands.
        #
        # It pays by TRANSFERRING out of the Treasury and never by minting
        # (S4-1). `add()` keeps exactly one production caller, CmdEconomy above.
        self.add(CmdWork())
        # Begin a fight, MLD2's order (CT1, ML17; ML-T14b).
        self.add(CmdAttack())
        # The same fight, its act a shot (PJ3 (1), PJ4; PJ-T12).
        self.add(CmdShoot())
        # The loaded mark, outside a fight (PJ4 (3); PJ-T19).
        self.add(CmdLoad())
        # An aim, before the opening shot (PJ4 (5); PJ-T20a).
        self.add(CmdAim())
        # Leave off whatever the timed-action slot holds (ML19, ML-T5).
        self.add(CmdStop())
        # The setting and the two standing lists (CT5, CM1, MLD5; ML-T19).
        self.add(CmdTactics())

        self.add(CmdPWTrade())

        # Clothing: wear/remove/cover/uncover. CmdInventory
        # (commands/inventory_commands.py) is clothing's 'inventory' (inv, i),
        # which splits worn and carried items, plus the "Carrying N/L ENC"
        # line (W2.2).
        self.add(CmdWear())
        self.add(CmdRemove())
        self.add(CmdCover())
        self.add(CmdUncover())
        self.add(CmdInventory())

        # The hands (commands/gear_commands.py, Gear GR-T8): `wield`, alias
        # `hold`, and `unwield`; the rules are world/gear.py's.
        self.add(CmdWield())
        self.add(CmdUnwield())

        # Containers and corpse looting (commands/inventory_commands.py).
        # CmdGet is the containers contrib's 'get', which also supports
        # 'get <obj> from <container>' (checks the container's get_from lock),
        # minus the contrib's refusal line after a ceiling refusal (W2.2 Q3).
        # CmdPut is the contrib's 'put <obj> in <container>', minus the
        # contrib's refusal line after a project at_pre_put_in has said why
        # (W4.2 Q2); only containers accept it (ObjectParent, W4.2 Q3).
        # Deliberately NOT the full ContainerCmdSet -- that bundles
        # CmdContainerLook, which would clobber extended_room's seasonal look.
        # CmdDrop and CmdGive are Evennia's 'drop' and 'give' with a number,
        # one of identical things with none (Projectiles PJ-T6, PJD10).
        self.add(CmdGet())
        self.add(CmdPut())
        self.add(CmdDrop())
        self.add(CmdGive())

        # Names (NM4, NM-T5): the project's recog and forget on the contrib's
        # RecogHandler. The contrib's CmdRecog is not added: it takes anything
        # in the room as a target and its forget works only in the room.
        # Keys verified free: no `recog` or `forget` in Evennia's default
        # cmdsets or in our own commands.
        self.add(CmdRecog())
        self.add(CmdForget())
        # introduce (NM-T6): the truthful side, a new command -- the contrib
        # has none. Key verified free in the same inventory.
        self.add(CmdIntroduce())

        # say, emote and pose (NM-T7; K7, UP20). The contrib's three, each
        # through commands/names_commands.py's send_emote/parse_emote, which
        # remove the `/N` the contrib's parser leaves of a numbered reference;
        # pose also catches the parser's error (lock 1 C, Adam 2026-11-15).
        # Added after the default set, they replace Evennia's say and pose by
        # key and alias: Evennia's pose owned ':' and 'emote', the contrib's
        # emote takes ':' (tests/test_names_speech.py). The contrib's sdesc,
        # mask and recog are not added (NM3, NM4).
        self.add(CmdSay())
        self.add(CmdEmote())
        self.add(CmdPose())


class AccountCmdSet(default_cmds.AccountCmdSet):
    """
    This is the cmdset available to the Account at all times. It is
    combined with the `CharacterCmdSet` when the Account puppets a
    Character. It holds game-account-specific commands, channel
    commands, etc.
    """

    key = "DefaultAccount"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
        # Names NM-T14 (K1): `who` counts for players and lists for staff.
        self.add(CmdWho())


class UnloggedinCmdSet(default_cmds.UnloggedinCmdSet):
    """
    Command set available to the Session before being logged in.  This
    holds commands like creating a new account, logging in, etc.
    """

    key = "DefaultUnloggedin"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #


class SessionCmdSet(default_cmds.SessionCmdSet):
    """
    This cmdset is made available on Session level once logged in. It
    is empty by default.
    """

    key = "DefaultSession"

    def at_cmdset_creation(self):
        """
        This is the only method defined in a cmdset, called during
        its creation. It should populate the set with command instances.

        As and example we just add the empty base `Command` object.
        It prints some info.
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
