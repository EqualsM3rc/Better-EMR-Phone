A Ren'Py 7.4.9+ phone framework inspired by the phone used in the DDLC mod, Doki Doki Exit Music Redux.

Credit elckarow (formerly Elckarow#8399) [Official documentation can be found here](https://better-emr-phone.readthedocs.io/en/stable/).

Updated for modern Ren'Py by [EqualsM3rc](https://github.com/EqualsM3rc).

This framework was originally intended for DDLC modding. If you are not making a DDLC mod, you are not allowed to use MC's, Natsuki's, Sayori's, Monika's and Yuri's phone icon.

![](https://github.com/Elckarow/Better-EMR-Phone/assets/101005497/63bda61b-ea12-436f-bf00-078b6bc85851)

![](https://github.com/Elckarow/Better-EMR-Phone/assets/101005497/6f6f3f7d-1a74-40fd-9b24-2310221f381b)

![](https://github.com/Elckarow/Better-EMR-Phone/assets/101005497/b7586874-8919-4888-a31d-53006e7426dd)

---

# How to setup?

- Download the latest release
- Copy/Paste the `00phone` folder into your `game` folder, **NOT** into `mod_assets`. You should end up with `game/00phone/`.
- Launch your game and call one of the example labels from `00phone/definitions/02examples.rpy`, like `phone_example_chat`.
- It works? Perfect!

The folder's name starts with a digit so that Ren'Py loads it before your own scripts, which need the `phone` statements it defines. You can rename it (keep a digit at the start), but it must stay directly inside `game`.

# How to use it?

The tutorial is inside the phone's folder, as comments you can read and copy from. Open these two files, in this order:

1. **`00phone/definitions/01definitions.rpy`**: the phone's setup. It explains the phone characters and how to add your own, and it's where your own characters and chats go.
2. **`00phone/definitions/02examples.rpy`**: commented examples of everything else: creating chats, texting, group chats, missed messages, phone calls, video calls, and letting the player use the phone. Each example says when to use it, and you can try them in game with `call phone_example_chat` and the others listed at the top of the file.

Once you don't need the examples anymore, delete both `02examples.rpy` and `02examples.rpyc`, or the example chats will stay in the phone's messages app.
