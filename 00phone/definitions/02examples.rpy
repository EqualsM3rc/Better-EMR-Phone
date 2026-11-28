################################################################################
## Better EMR Phone examples
################################################################################
#
# Everything in this file is an example. Delete it once you don't need it
# anymore: the chats it creates show up in the phone's messages app as soon
# as the game starts.
#
# Try them from your script with:
#
#   call phone_example_chat         a one-on-one text chat
#   call phone_example_group_chat   a group chat
#   call phone_example_call         a phone call
#   call phone_example_video_call   a video call
#   call phone_example_browse       let the player use the phone freely


################################################################################
## Creating chats
################################################################################
#
# Every conversation is a *group chat*, even one between two people. A chat
# has a name, an icon, a unique key, and its members (phone character keys).
# There are two ways to create one.

# 1. With `default` (/!\ not `define`, chats hold save data).
default example_sayori_chat = phone.group_chat.GroupChat("Sayori", phone.asset("sayori_icon.png"), "example_sayori").add_character("mc").add_character("s")

# 2. With `init phone register`. It can also fill in the chat's history, so
#    old messages are already there the first time the player opens it.
init phone register:
    define "Literature Club":
        key "example_club"
        icon phone.asset("default_icon.png")
        add "mc" add "s" add "m" add "y" add "n"
        # Optional extras:
        #   as example_club_chat   also store the chat in this variable
        #   transient              wipe the chat after every discussion

    time year 2023 month 6 day 4 hour 21 minute 3
    "m" "Reminder: club meeting tomorrow, everyone!"
    "n" "We KNOW, Monika."
    "y" "Thank you for the reminder."

default example_going_to_sayoris = False


################################################################################
## A one-on-one chat
################################################################################

label phone_example_chat:
    "My phone buzzes."

    # `phone discussion` opens the phone on a chat, given by its key (or variable).
    phone discussion "example_sayori":
        # `time` adds a date divider. Any part you leave out is taken from the
        # chat's last date. `time auto True` uses the phone's current date.
        time year 2023 month 6 day 5 hour 7 minute 45

        # A message: a character key, then the text. "typing..." shows first
        # (based on their cps), then the game waits for a click.
        "s" "Gooood morning!!"
        "s" "Are you awake yet?"

        # `delay` changes what happens after a message:
        #   (no delay)   wait for a click
        #   delay 0.8    wait 0.8 seconds, then keep going on its own
        #   delay -1     don't wait at all
        "s" "{i}Helloooo?{/i}" delay 0.8
        "s" "{emoji=sob}{emoji=sob}" delay 0.8

        # `type` shows "typing..." without sending anything. `value` is a number
        # of seconds, or a text (it then lasts as long as typing that text would).
        type "mc" value 1.5 delay -1
        "mc" "I'm up, I'm up."

        # Text tags work. Emojis use {emoji=name}, where name is a file from
        # 00phone/assets/emojis/ without its extension.
        "s" "Yay! {emoji=wave} I'm making {b}pancakes{/b} {emoji=hearteyes}"

        # `image` sends a picture: an image name or any displayable.
        # `time` is how long it takes to send.
        image "s" "bg sayori_bedroom" time 1.5
        "s" "Wanna come over before school?"

        # `menu` lets the player choose MC's reply. Each choice runs its block.
        menu:
            "Sure, on my way!":
                "mc" "Sure, on my way!"
                "s" "{emoji=heart}"
                # `$` (and `python:`) run Python, like anywhere else.
                $ example_going_to_sayoris = True

            "Can't, see you at school.":
                "mc" "Can't, see you at school."
                "s" "Booo {emoji=thumbsdown}"
                $ example_going_to_sayoris = False

    # The phone stays on screen between discussion blocks, so the story can
    # carry on around it.
    "Classic Sayori."

    # `phone discussion` without a chat continues the current one.
    phone discussion:
        # `if` / `elif` / `else` work inside discussions too.
        if example_going_to_sayoris:
            "s" "Don't take too long, they'll get cold!"
        else:
            "s" "Save me a seat at lunch then!"

    # Closes the phone.
    phone end discussion

    return


################################################################################
## A group chat
################################################################################

label phone_example_group_chat:
    # `phone register` adds messages without showing anything, like messages
    # that came in while the player was busy. They're there when the chat opens.
    phone register "example_club":
        time auto True
        "n" "Did anyone else finish their poem?"
        "s" "Nope! {emoji=laugh}"

    "Huh, the club chat is busy."

    phone discussion "example_club":
        # `pause` waits for a click, giving the player time to read.
        pause

        "m" "Ahaha, there's still time."

        # `label` adds a line of info text in the middle of the chat.
        label "Monika pinned a message"

        # `audio` sends a voice message the player can play.
        audio "n" "<to 8.0>bgm/2.ogg" time 2.0
        "n" "That's what Sayori sounds like every morning, by the way."
        "s" "HEY"

        # Add `if <condition>` to a choice to only offer it sometimes.
        # `delay` (first line of the menu) is the pause before the choices show.
        menu:
            delay 0.5

            "Sayori made me pancakes this morning." if example_going_to_sayoris:
                "mc" "Sayori made me pancakes this morning."
                "n" "...I'm coming next time."

            "I'll finish mine tonight.":
                "mc" "I'll finish mine tonight."
                "y" "I look forward to reading it."

    phone end discussion

    return


################################################################################
## Phone calls
################################################################################

label phone_example_call:
    # `phone call` takes the key of who's calling. Lines are said by the call
    # speakers from 01definitions.rpy.
    phone call "s"
    phone_s "Ohayouuu!!!!!!!!!!!!!!!!"
    phone_mc "Hey!"
    "Why is she always this energetic?"
    phone end call

    # The call is now in both characters' call history.
    # (`phone call "s" nosave` leaves it out.)
    "..."

    return

label phone_example_video_call:
    # Show what the camera sees on the video call layer before calling.
    # It's cleared when the call ends.
    show bg sayori_bedroom onlayer phone_video_call
    show sayori 1a onlayer phone_video_call

    phone call "s" video
    phone_s "Look, I cleaned my room!"
    phone_mc "...Did you, though?"
    phone end call

    return


################################################################################
## Letting the player use the phone
################################################################################

label phone_example_browse:
    "I take out my phone."

    # Opens the home screen. The player can open apps, read chats and check
    # the call history, then closes the phone to continue.
    $ phone.call_screen("phone")

    "I put it away."

    return
