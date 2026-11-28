################################################################################
## Phone characters
################################################################################
#
# Everyone who owns a phone, texts, or calls needs a *phone character*:
#
#   phone.character.Character(name, icon, key, cps, color)
#
#   name   The name shown in chats, contacts and calls.
#   icon   Their profile picture (any displayable).
#   key    A short unique id. You use it everywhere else to refer to this
#          character: "s" in `"s" "hi!"`, `phone call "s"`, `add "s"`...
#   cps    How fast they type, in characters per second. Before each of their
#          messages, "typing..." shows for (length of message / cps) seconds.
#   color  The color of their text bubbles.
#
# /!\ Phone characters MUST use `default`, not `define`. They hold save data
# (their chats, call history, apps), so they need to be saved with the game.

default pc_sayori  = phone.character.Character("Sayori",  phone.asset("sayori_icon.png"),  "s",  21, "#22Abf8")
default pc_mc      = phone.character.Character("MC",      phone.asset("mc_icon.png"),      "mc", 35, "#484848")
default pc_yuri    = phone.character.Character("Yuri",    phone.asset("yuri_icon.png"),    "y",  20, "#a327d6")
default pc_monika  = phone.character.Character("Monika",  phone.asset("monika_icon.png"),  "m",  40, "#0a0")
default pc_natsuki = phone.character.Character("Natsuki", phone.asset("natsuki_icon.png"), "n",  45, "#fbb")

# Whose phone the player is looking at. Messages from this character show up
# on the right side of chats, and the messages app lists their chats.
default pov_key = "mc"


################################################################################
## Phone call speakers
################################################################################
#
# During a `phone call`, lines are said by a regular Ren'Py Character that uses
# the phone's say screen and styles. Each character who talks on a call needs
# one (only the name and these three properties matter):

define phone_s  = Character("Sayori",  screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_mc = Character("MC",      screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_y  = Character("Yuri",    screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_m  = Character("Monika",  screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_n  = Character("Natsuki", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")

# Plain narration ("...") during a call is handled for you.


################################################################################
## Apps and calendar
################################################################################
#
# The "all characters" functions run when the game starts, so they also cover
# any phone character you add with `default` (see below).

init 100 python in phone.application:
    add_app_to_all_characters(message_app)
    add_app_to_all_characters(call_history_app)
    add_app_to_all_characters(calendar_app)

init 100 python in phone.calendar:
    add_calendar_to_all_characters(2023, 6, MONDAY)


################################################################################
## Adding a new character
################################################################################
#
# 1. Put their icon somewhere in your game folder, e.g. "mod_assets/phone/rose_icon.png".
#    It's scaled down to fit, not cropped, so make it square and already shaped
#    the way you want (the Doki icons are round PNGs with a transparent background).
#
# 2. Create the phone character with a new, unique key ("rose" here):
#
#        default pc_rose = phone.character.Character("Rose", "mod_assets/phone/rose_icon.png", "rose", 30, "#e06666")
#
#    `phone.asset("...")` is only a shortcut for files inside the phone's own
#    assets folder, so give your own files their normal path instead.
#
# 3. If they'll talk on phone calls, give them a speaker too:
#
#        define phone_rose = Character("Rose", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
#
# 4. That's it. Use "rose" wherever a character key is expected: in chats
#    (`"rose" "hello!"`), in group chats (`add "rose"`), and for calls
#    (`phone call "rose"`, then `phone_rose "Hi!"`).
#
# To see the game from their phone instead of MC's: $ pov_key = "rose"
#
# See 02examples.rpy for chats, group chats and calls.
