################################################################################
## Better EMR Phone examples
################################################################################
#
# This file shows how to use the phone, with examples you can copy.
# It has two parts:
#
#   PART 1 - SETUP
#       Things that exist from the very start of the game, like chats.
#       They go OUTSIDE of any label, and happen on their own.
#       Put your own in 01definitions.rpy.
#
#   PART 2 - STORY
#       Things that happen at a specific moment of your story, like getting
#       a text or a call. They go INSIDE your labels, at the moment you want
#       them to happen.
#
# To see an example in your game, add one of these lines to your script:
#
#   call phone_example_chat
#   call phone_example_group_chat
#   call phone_example_call
#   call phone_example_video_call
#   call phone_example_browse
#
# When you don't need the examples anymore, delete this file AND the
# 02examples.rpyc file next to it. Until then, the example chats will show up
# in the phone's messages app.


################################################################################
## PART 1 - SETUP
################################################################################

## Creating a chat #############################################################
#
# Characters can only text each other inside a chat. Every conversation needs
# its own chat, even one between just two people.
#
# A chat between MC and Sayori:

init phone register:
    define "Sayori":                            # The chat's name, shown at the top of the phone.
        key "example_sayori"                    # The chat's id. Your story uses it to open the chat.
        icon phone.asset("sayori_icon.png")     # The chat's picture.
        add "mc" add "s"                        # Who is in the chat: their phone character keys.

# A group chat with the whole club.
#
# The messages under the `define` block are already in the chat when the game
# starts, as if they had been sent before the story begins.

init phone register:
    define "Literature Club":
        key "example_club"
        icon phone.asset("default_icon.png")
        add "mc" add "s" add "m" add "y" add "n"

    time year 2023 month 6 day 4 hour 21 minute 3
    "m" "Reminder: club meeting tomorrow, everyone!"
    "n" "We KNOW, Monika."
    "y" "Thank you for the reminder."


## A variable for the examples #################################################
#
# A normal Ren'Py variable. The examples below use it to remember what the
# player picked.

default example_going_to_sayoris = False


################################################################################
## PART 2 - STORY
################################################################################

## Texting #####################################################################
#
# Use this when a character texts MC during the story.

label phone_example_chat:
    "My phone buzzes."

    # Shows the phone, opened on a chat. Use the chat's key from PART 1.
    phone discussion "example_sayori":

        # Adds a date line in the chat.
        time year 2023 month 6 day 5 hour 7 minute 45

        # A message: who sends it (their key), then the text.
        # The phone shows "typing...", then the message, then waits for a click.
        "s" "Gooood morning!!"
        "s" "Are you awake yet?"

        # With `delay`, the game doesn't wait for a click. It waits this many
        # seconds and then continues on its own.
        "s" "{i}Helloooo?{/i}" delay 1.0
        "s" "{emoji=sob}{emoji=sob}" delay 1.0

        # Shows "typing..." for this many seconds, without sending a message.
        # `delay 0` goes straight to the next line.
        type "mc" value 1.5 delay 0

        # Messages from MC show on the right side.
        "mc" "I'm up, I'm up."

        # Text tags like {b} and {i} work as usual.
        # For an emoji, write {emoji=NAME}, where NAME is the name of a file in
        # game/00phone/assets/emojis, without the ".png".
        "s" "Yay! {emoji=wave} I'm making {b}pancakes{/b} {emoji=hearteyes}"

        # Sends a picture. Use the name of an image from your game.
        image "s" "bg sayori_bedroom"
        "s" "Wanna come over before school?"

        # Lets the player choose what MC answers. Under each choice, write what
        # happens if the player picks it.
        menu:
            "Sure, on my way!":
                "mc" "Sure, on my way!"
                "s" "{emoji=heart}"
                # Lines starting with $ work like anywhere else in Ren'Py.
                # Here, it remembers the choice for later.
                $ example_going_to_sayoris = True

            "Can't, see you at school.":
                "mc" "Can't, see you at school."
                "s" "Booo {emoji=thumbsdown}"
                $ example_going_to_sayoris = False

    # The phone stays on screen, so the story can go on around it.
    "Classic Sayori."

    # To add more messages to the chat that's already open, write
    # `phone discussion:` without a key.
    phone discussion:

        # `if` and `else` work like anywhere else in Ren'Py.
        if example_going_to_sayoris:
            "s" "Don't take too long, they'll get cold!"
        else:
            "s" "Save me a seat at lunch then!"

    # Hides the phone. Always finish with this.
    phone end discussion

    return


## Group chats and missed messages #############################################
#
# Group chats work exactly like texting above. This example also shows a few
# more things you can put in a chat.

label phone_example_group_chat:
    # Use `phone register` for messages sent while MC isn't looking at the phone.
    # They're added to the chat without showing the phone. MC will see them the
    # next time the chat is opened.
    phone register "example_club":
        time year 2023 month 6 day 5 hour 7 minute 50
        "n" "Did anyone else finish their poem?"
        "s" "Nope! {emoji=laugh}"

    "Huh, the club chat is busy."

    phone discussion "example_club":
        # Waits for a click, so the player has time to read the missed messages.
        pause

        "m" "Ahaha, there's still time."

        # Adds a small line of text in the middle of the chat.
        label "Monika pinned a message"

        # Sends a voice message that the player can play.
        # Use the path to an audio file from your game.
        audio "n" "<to 8.0>bgm/2.ogg"
        "n" "That's what Sayori sounds like every morning, by the way."
        "s" "HEY"

        # Add `if` after a choice to only show it when something is true.
        # This one only shows if the player went to Sayori's in the first example.
        menu:
            "Sayori made me pancakes this morning." if example_going_to_sayoris:
                "mc" "Sayori made me pancakes this morning."
                "n" "...I'm coming next time."

            "I'll finish mine tonight.":
                "mc" "I'll finish mine tonight."
                "y" "I look forward to reading it."

    phone end discussion

    return


## Phone calls #################################################################
#
# Use this when a character calls MC.

label phone_example_call:
    # Starts a call. Use the key of the character who's calling.
    phone call "s"

    # During the call, characters talk with their call speakers from
    # 01definitions.rpy (phone_s, phone_mc...).
    phone_s "Ohayouuu!!!!!!!!!!!!!!!!"
    phone_mc "Hey!"

    # Narration works as usual.
    "Why is she always this energetic?"

    # Ends the call. It's saved in the call history app.
    phone end call

    "..."

    return


## Video calls #################################################################
#
# Use this for a call where MC can see the other character.

label phone_example_video_call:
    # Before the call, show what the camera sees. Use `show` with
    # `onlayer phone_video_call`, the background first.
    show bg sayori_bedroom onlayer phone_video_call
    show sayori 1a onlayer phone_video_call

    # Add `video` to start a video call.
    phone call "s" video

    phone_s "Look, I cleaned my room!"
    phone_mc "...Did you, though?"

    # Ends the call and hides the video.
    phone end call

    return


## Letting the player use the phone ############################################
#
# Use this when the player should look through the phone on their own: read
# chats, check the call history, open the calendar...

label phone_example_browse:
    "I take out my phone."

    # Shows the phone's home screen. The story continues when the player
    # clicks outside of the phone.
    $ phone.call_screen("phone")

    "I put it away."

    return
