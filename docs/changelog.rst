Changelog
=========

*See* ``Incompatible Changes`` *for additional information.*

A list of all the changes throughout the versions, starting from 3.0.0.

3.3.0
-----

* A new function ``phone.discussion.set_up_group_chat``.
* Fixed a crash on game start (``'Init' object has no attribute 'varname'``) when an ``init phone register`` block defines a group chat with ``as``. The ``as`` variable is now also actually created, and dotted names work.
* Fixed ``SyntaxWarning: invalid escape sequence '\$'`` on Python 3.12+.
* All init priorities are now within the -999 to 999 range, so lint no longer warns about them. The relative order of the phone's init blocks is unchanged.
* Everything now lives in a single ``00phone`` folder. ``01statements.rpy`` is now ``00phone/01statements.rpy``, ``phone/01main.rpy`` is now ``00phone/02main.rpy`` and ``phone_stuff.rpy`` is now ``00phone/utils.rpy``.
* A new config variable ``phone.config.phone_dir``. The phone's folder is detected automatically, so it can be renamed (it must stay directly inside ``game``).
* Auto emojis are now also found when the game's files are packed into ``.rpa`` archives.
* Removed the "ddu" example group chat.
* New commented examples in ``00phone/definitions/02examples.rpy``, covering chats, group chats, every discussion statement, phone and video calls, and opening the phone for the player.
* ``01definitions.rpy`` now defines phone call speakers for all five characters (``phone_s``, ``phone_mc``, ``phone_y``, ``phone_m``, ``phone_n``) and explains how to add your own characters.
* Lint no longer reports audio using partial playback (``"<from 1.0 to 5.0>file.ogg"``) as not loadable.
* Fixed ``GroupChat.number_of_messages_sent`` crashing when given a character.
* Releases now come with a zip that only contains the ``00phone`` folder.

3.2.2
-----

* The ``phone call`` statement can now take a ``nosave`` clause.
* Added new default emojis.
* 4 new functions ``phone.asset``, ``phone.path_join``, ``phone.short_name`` and ``phone.execute_default``.
* ``GroupChat.short_name`` and ``Character.short_name`` are now deprecated. See the new ``phone.short_name`` function.
* Reworked a bit the ``phone_contacts`` screen.
* Reset the yadjustment when starting a phone discussion.
* 7 new phone config variables.
* Fixed an issue where changes applied to a calendar would persist when going back to the main menu.

3.2.1
-----

* Checks for the correct version before appending to ``config.detached_layers``.

3.2.0
-----

* Group chats can now be transient. A transient group chat will be cleared once a discussion is over.
* Added video phone calls.
* A battery level of 0% will now display an empty battery (as it should).
* Added the ``pause`` phone discussion statement.
* Can now start a phone discussion when another discussion is going on.

3.1.1
-----

* Clearer error messages when a group chat / phone character isn't defined.
* Document some GUI variables.
* Phone definitions will now work on an already existing save. Before, if you had a save where no group chat was defined (this is just an example), that you created a group chat, and then loaded that save, the group chat wouldn't be registered. This change replicates the behavior of the ``default`` statement, allowing creators to, for instance, add this framework to an already released game. After loading the save, rollback will be blocked in such cases.
* Fixed an issue where running ``PhoneMenu`` during an interaction would block the player from advancing after returning.

3.1.0
-----

* Improved lint.
* ``phone.discussion.date`` and ``phone.discussion.register_date`` now accept ``None`` and ``True`` values (before, only the ``date`` phone statement could use ``None`` values).
* ``phone.discussion.date`` and ``phone.discussion.register_date`` now accept two new arguments: ``second`` and ``auto``.
* The ``image`` phone statement and ``phone.discussion.image`` can now take any displayable.
* Fixed an issue with ``gui.phone_message_label_null_height``.
* Added ``phone.config.discussion_callbacks``.

3.0.3
-----

* Fixed the ``calendar`` app layout.

3.0.2
-----

* Fixed the ``pass`` phone discussion statement.

3.0.1
-----

* Phone messages now respect the ``delay`` property.
* Phone labels can now accept ``None`` values.
* The audio icon in the status bar now uses ``preferences.get_mixer`` on 7.6/8.1+ and ``preferences.get_volume`` on other Ren'Py versions.
* A new function has been introduced to the ``phone.character`` namespace: ``get_all()``.
* A new function has been introduced to the ``phone.group_chat`` namespace: ``get_all()``.

3.0.0
-----

* None