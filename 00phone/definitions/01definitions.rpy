################################################################################
## Phone setup
################################################################################
#
# Everything in this file is SETUP: it happens on its own when the game starts.
# This is where your phone characters and chats go.
#
# To learn how to use the phone in your story, see 02examples.rpy.


################################################################################
## Phone characters
################################################################################
#
# Everyone who has a phone, texts, or calls needs a phone character:
#
#   phone.character.Character(name, icon, key, cps, color)
#
#   name   The name shown in chats, contacts and calls.
#   icon   Their profile picture, from the 00phone/assets folder.
#   key    A short id, different for every character. You use it everywhere
#          else to say who is texting or calling: "s" is Sayori, "mc" is MC...
#   cps    How fast they type, in characters per second. Before each of their
#          messages, "typing..." shows for (length of the message / cps) seconds.
#   color  The color of their messages.
#
# Always use `default` for these, not `define`.

default pc_sayori  = phone.character.Character("Sayori",  phone.asset("sayori_icon.png"),  "s",  21, "#22Abf8")
default pc_mc      = phone.character.Character("MC",      phone.asset("mc_icon.png"),      "mc", 35, "#484848")
default pc_yuri    = phone.character.Character("Yuri",    phone.asset("yuri_icon.png"),    "y",  20, "#a327d6")
default pc_monika  = phone.character.Character("Monika",  phone.asset("monika_icon.png"),  "m",  40, "#0a0")
default pc_natsuki = phone.character.Character("Natsuki", phone.asset("natsuki_icon.png"), "n",  45, "#fbb")

# The player is looking at MC's phone: MC's messages show on the right side of
# chats, and the messages app lists MC's chats.
default pov_key = "mc"


################################################################################
## Phone call speakers
################################################################################
#
# During a phone call, characters talk with these instead of their usual
# characters. Every phone character needs one.

define phone_s  = Character("Sayori",  screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_mc = Character("MC",      screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_y  = Character("Yuri",    screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_m  = Character("Monika",  screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_n  = Character("Natsuki", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")


################################################################################
## Apps and calendar
################################################################################
#
# Every phone character gets these apps automatically. The calendar app shows
# June 2023. You don't need to change anything here.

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
# Example: adding a character called Rose.
#
# 1. Put her icon in the phone's assets folder:  game/00phone/assets/rose_icon.png
#    The phone only shrinks the icon, it doesn't cut it, so use a square image
#    that's already round with a transparent background, like the Doki icons.
#
# 2. Add her phone character under the other phone characters above
#    (copy the line without the "#"):
#
#        default pc_rose = phone.character.Character("Rose", phone.asset("rose_icon.png"), "rose", 30, "#e06666")
#
#    "rose" is her key.
#
# 3. Add her call speaker under the other call speakers above
#    (copy the line without the "#"):
#
#        define phone_rose = Character("Rose", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
#
# Rose can now be added to chats, text, and call. See 02examples.rpy for how.


################################################################################
## Chats
################################################################################
#
# Add your own chats below this line. PART 1 of 02examples.rpy shows how.

