Incompatible Changes
====================

A list of all changes that may require you to modify some of your code.

3.3.0
-----

* The phone moved into a single ``00phone`` folder. When updating, delete the old ``phone`` folder, ``01statements.rpy`` and ``phone_stuff.rpy`` **along with their** ``.rpyc`` **files** (Ren'Py still loads a ``.rpyc`` whose ``.rpy`` is gone), then copy in the new ``00phone`` folder.
* ``phone.config.basedir`` now defaults to ``"00phone/assets/"``. Paths written by hand as ``"phone/assets/..."`` need updating; use ``phone.asset(...)`` instead.
* The "ddu" example group chat, its ``thanks_for_using_my_framework`` variable and the ``phone_discussion_test`` label have been removed.
* The ``phone_call_test`` label is now ``phone_example_call``, in ``00phone/definitions/02examples.rpy``.
* The phone's init blocks that used priorities 1000, 1400 and 1500 now use 997, 998 and 999. Code that relied on running between them, or after them at a priority below 1000, may need to adjust.

3.2.2
-----

* The ``phone.config`` and ``phone.emojis`` namespaces now behave the same way as renpy's ``config``. The ``default`` statement cannot be used to declare a variable in those namespaces.
* The ``phone.calendar.add_calendar`` and ``phone.calendar.add_calendar_to_all_characters`` functions have had their signature changed.

3.2.1
-----

* None

3.2.0
-----

* The ``Quit`` button in the ``phone`` screen has been removed in place of a dismiss-like button.
* The ``pass`` phone discussion statement now doesn't do anything, like a regular ``pass`` statement. To wait for a user input, see the ``pause`` phone discussion statement.

3.1.1
-----

* The ``phone register`` statement can't be ran during init phase anymore. Use the ``init phone register`` statement instead.
* ``auto`` can't be used anymore for the ``time`` statement in the ``init phone register`` statement.

3.1.0
-----

* None

3.0.3
-----

* None

3.0.2
-----

* None

3.0.1
-----

* None

3.0.0
-----

* Functions and classes related to phone characters have been moved in the ``phone.character`` namespace.
* Functions and classes related to group chats have been moved in the ``phone.group_chat`` namespace.