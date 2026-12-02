"""
Names a player reads and names a player types (Names, Task NM-T12).

    from world import names
    names.line_start(obj, looker)     # "Mia of the Ford", "A weathered woman"
    names.name_to_type(looker, char)  # "mia of the Ford", "weathered"
    names.name_to_type_here(looker, char)  # the same, or "a weathered woman"
    names.pronoun(char, "your")       # "her", "his", "their"
    names.InSentence(body)            # "the rabbit", for a `mapping`
    names.find_other(caller, text)    # the body a command names, or None

A NAME TO TYPE IS NOT A NAME TO READ (UP15, K5)
-----------------------------------------------
A line that tells a player what to type must give a word the player's own
search finds (lessons candidate: the harvest refusal once printed the display
name as the thing to type). The lesson's offer printed the teacher's key,
which a stranger cannot type and should not be told. `name_to_type` gives
what this looker can type for that character: their recog, whole and as they
wrote it, or else one word of the short description -- the first after an
article (*a weathered woman* -> *weathered*), as the Names note's UP15 has
it. The student's search (`commands/crafting_commands.py:1457`) is over the
teacher alone and matches the start of any word of either, so one word is
enough; a recog is given whole because it is what the player chose to call
someone. Never the key.

A composed description (NM-T15) begins with its most changeable words, a
state or a garment, which may be gone before the player types them. So for a
character with appearance facts the word is its fixed core's -- the feature,
or *hooded* while a hood is worn -- which is never dropped (NM-T15 lock 2 A).

`name_to_type_here` is for a search over the looker's whole room (NM-T13b
lock 1 C; the `trade` answer line): one word can find two people there --
*normal* finds every new character -- so the word is given only when the
looker's own search with it finds that character alone; otherwise the whole
short description, which finds them exactly unless two share it.

A NAME AT THE START OF A LINE (NM-T12 lock 2 A)
-----------------------------------------------
`line_start` is `$You()`'s rule for a line sent to one reader, which goes
through `msg` and not the funcparser: the name as the reader knows it, the
first character up and the rest as written (`capital`). It works for any
object -- a thing's key gets its capital too. A statue's name starts with a
colour code, and stays as `$You()` would write it: *stone statue of ...*.
A sentence that names a body asks for the name below instead.

A BODY IN A SENTENCE (Close Combat MLD11)
-----------------------------------------
A creature's key and a statue's row read well in a room's list and not
inside a sentence: *You fell rabbit.*, *...against stone statue of Test.*
Each body gives its own name for a sentence, `name_in_sentence(looker)` on
`Character` and `Creature`: *the rabbit*, *the stone statue of ...*, a
living character as `get_display_name` gives it. `get_display_name` itself
is not touched, since every names command reads it.

A line through the funcparser hands `InSentence(body)` in its `mapping`:
`$You(creature)` then reads `name_in_sentence` per receiver, with its
capital where the name opens the line, and `$you(creature)` without. A line
to one reader through `msg` calls `name_in_sentence(looker)` itself.

WHOM A COMMAND FINDS (Close Combat MLD11, ML17; ML-T16)
-------------------------------------------------------
`attack`, `treat` and `operate` find the body they act on through one
helper, `find_other(caller, text)`, which answers like `caller.search`: the
object, or None once the caller has been told. In this order:

1. `me` or `self` is the caller, and `here` the caller's room, read here:
   Evennia answers them only when the caller or the room is among the
   candidates (6.1.0 `objects.py:559`), and otherwise hands the object on
   as the search's text, which rpsystem cannot read (a `TypeError` at
   `rpsystem.py:1344`; `attack here` raised it before ML-T16).
2. The search, over the room's contents without the caller, so a word the
   caller shares with another finds the other, and a multimatch neither
   lists nor counts the caller. Its numbering is still Names' (BACKLOG).
3. The caller, for a Builder's own `#dbref`, which Evennia searches
   globally (`objects.py:585`) whatever the candidates.
4. The room (ML17, TR2): anything not in the caller's room is `NOT_HERE`.
   Only a Builder's `#dbref` reaches it; a player's `#dbref` is searched as
   a name (`use_dbref`, `manager.py:446`) and is not found.

What the caller is to the command is the command's: `attack` refuses a
blow at oneself, `treat me` treats oneself, and `operate` refuses by its
own rule. The room is the command's too: each refuses it as no body, as
`treat` did before ML-T16.

A PRONOUN OUTSIDE THE FUNCPARSER (NM-T15b)
-----------------------------------------
`pronoun` is `$pron()` for a line built with `%` or an f-string, such as the
barter contrib's frames: Evennia's own table read for the character's
`gender`, in the third person, as another reads it. It is given the second
person form, as `$pron()` is (*your*, *you*, *yourself*). Anything without a
`gender` reads singular *they*, never *it*.

MULTIPLAYER
-----------
All read state and write nothing; `find_other` sends the search's own
lines and `NOT_HERE` to the caller, and nothing else.
"""

import string

from evennia.utils.verb_conjugation.pronouns import pronoun_to_viewpoints

from typeclasses.characters import capital
from world import sdesc as sdesc_rules

ARTICLES = frozenset({"a", "an", "the"})

# `find_other`: what a command names is not in the caller's room (ML17).
NOT_HERE = "That is not here."

# `find_other`: the words that name the caller, read before the search;
# `here`, the caller's room, is read beside them.
_ONESELF = frozenset({"me", "self"})
_HERE = "here"


class InSentence:
    """
    A body as a sentence names it, for a line's `mapping` (MLD11).

        location.msg_contents(
            "$You(creature) dies.", mapping={"creature": InSentence(rabbit)})

    The funcparser's `$You(key)` reads `get_display_name(looker=receiver)`
    from what the mapping holds and passes no other kwargs
    (funcparser.py:1260, :1349), so a flag on the call cannot ask for the
    sentence's name -- the reason `_Sleeper` exists too
    (typeclasses/characters.py). This answers with the body's
    `name_in_sentence`, per receiver.

    `gender` is the body's, and only if it has one: `$pron()` asks
    `hasattr` (funcparser.py:1612), so a creature still reads *it*.

    It equals its body, so the body reading a line about itself gets *you*
    and `$conj()` conjugates for it (funcparser.py:1249, :1338). Only this
    side answers: `body == InSentence(body)` is False, since Evennia's
    objects compare by their own rules. The funcparser asks the mapping's
    side first, which is all it needs; never put a wrapper in `exclude` or
    hand it as `from_obj`.

    Holds a reference and reads at the moment of the line; stores nothing.
    """

    def __init__(self, body):
        self.body = body

    def get_display_name(self, looker=None, **kwargs):
        return self.body.name_in_sentence(looker, **kwargs)

    @property
    def gender(self):
        # An AttributeError here makes `hasattr` False, as for the body.
        return self.body.gender

    def __eq__(self, other):
        return self.body == (other.body if isinstance(other, InSentence) else other)

    def __hash__(self):
        return hash(self.body)


def name_to_type(looker, char):
    """
    The name `looker` can type for `char`: their recog for it, else the word
    of its fixed core -- the feature, or *hooded* -- for a composed
    description (NM-T15 lock 2 A), else the first word of its short
    description that is not an article, else the whole short description.

    Args:
        looker (Object): who will type it.
        char (Object): who it names; a character with `sdesc`, or anything
            else, for which the key is all there is.

    Returns:
        str: never empty for a character with a short description.
    """
    recog = _recog(looker, char)
    if recog:
        return recog
    core = _core_word(char)
    if core:
        return core
    sdesc = _sdesc(char)
    for word in sdesc.split():
        word = word.strip(string.punctuation)
        if word and word.lower() not in ARTICLES:
            return word
    return sdesc.strip()


def name_to_type_here(looker, char):
    """
    The name `looker` can type for `char` in a search over `looker`'s room:
    `name_to_type`'s word when that search finds `char` alone, else the whole
    short description. A recog is given whole either way.

    Args:
        looker (Object): who will type it; its search reads its own room.
        char (Object): who it names.

    Returns:
        str: the name to print.
    """
    recog = _recog(looker, char)
    if recog:
        return recog
    word = name_to_type(looker, char)
    found = looker.search(word, quiet=True)
    if list(found or []) == [char]:
        return word
    return _sdesc(char).strip()


def find_other(caller, text):
    """
    The body `text` names for `caller` in `caller`'s room (MLD11, ML17):
    `me`, `self` and `here` first, then the search without the caller, then
    the room. See *WHOM A COMMAND FINDS* above.

    Args:
        caller (Object): who searches; told why when nothing is found.
        text (str): what the caller typed, without a location.

    Returns:
        Object or None: the body, the caller for `me`, `self` or their own
            `#dbref`, the room for `here`; None once the caller has been
            told.
    """
    word = text.strip().lower()
    if word in _ONESELF:
        return caller
    room = caller.location
    if word == _HERE:
        if room is None:
            caller.msg(NOT_HERE)
        return room
    others = [obj for obj in room.contents if obj is not caller] if room else []
    found = caller.search(text, candidates=others)
    if not found:
        return None   # search() has told the caller
    if found is caller:
        return caller
    if room is None or found.location != room:
        caller.msg(NOT_HERE)
        return None
    return found


def _recog(looker, char):
    handler = getattr(looker, "recog", None)
    return handler.get(char) if handler is not None else None


def _core_word(char):
    return sdesc_rules.core_word(char) if hasattr(char, "sdesc") else None


def _sdesc(char):
    return char.sdesc.get() if hasattr(char, "sdesc") else char.key


def line_start(obj, looker):
    """`obj`'s name as `looker` reads it, to start a line: `$You()`'s capital."""
    return capital(obj.get_display_name(looker))


def pronoun(char, you_form):
    """
    `char`'s third-person pronoun for `you_form`, as another reads it: what
    `$pron(you_form)` gives every receiver but `char` (funcparser.py:1609).

    Args:
        char (Object): who it names; its `gender`, else singular *they*.
        you_form (str): the second-person form, as `$pron()` takes it --
            *your*, *you*, *yourself*.

    Returns:
        str: *her*, *his*, *their* ... in `you_form`'s case.
    """
    gender = getattr(char, "gender", "plural")
    _, third_person = pronoun_to_viewpoints(you_form, gender=gender)
    return third_person
