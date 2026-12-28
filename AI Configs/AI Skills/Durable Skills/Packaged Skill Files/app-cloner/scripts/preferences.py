"""Propose reviewed ordinary UI preference changes. Pure function; no I/O or authorization."""
import copy
import math

TEXT_KEYS = frozenset({"theme", "colorTheme", "language", "locale", "wordWrap"})
NUMBER_KEYS = frozenset({"fontSize", "editorFontSize", "uiScale"})
ALLOWED = TEXT_KEYS | NUMBER_KEYS

def merge_preferences(source, destination, approved_keys):
    """Return a deep copy of destination with explicit approved leaf updates.
    The caller verifies actual schema, owner, approval, idle state, base and
    privacy. This is not a general settings, plugin, or permission migration.
    """
    if type(approved_keys) not in (set, frozenset) or not approved_keys or not approved_keys <= ALLOWED:
        raise ValueError("specify exact reviewed UI preference keys")
    if type(source) is not dict or type(destination) is not dict:
        raise ValueError("expected JSON objects")
    src = source.get("userSettings", {})
    dst = destination.get("userSettings", {})
    if type(src) is not dict or type(dst) is not dict:
        raise ValueError("invalid preference object")
    proposal = copy.deepcopy(destination)
    for key in sorted(approved_keys):
        if key not in src:
            continue
        value = src[key]
        if key in TEXT_KEYS:
            if type(value) is not str or not value.strip() or len(value)>128 or any(ord(c)<32 for c in value):
                raise ValueError("invalid text preference")
        else:
            try:
                valid = type(value) in (int, float) and math.isfinite(value) and value > 0
            except OverflowError:
                valid = False
            if not valid:
                raise ValueError("invalid numeric preference")
        proposal.setdefault("userSettings", {})[key] = value
    return proposal
