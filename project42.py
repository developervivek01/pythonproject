"""DAY 42 - QR Code Maker"""

import qrcode

while True:
    print("\n--- QR CODE MAKER ---")
    print("1.Link or text")
    print("2.Contact card")
    print("3.WiFi")
    print("4.Exit")
    choice = input("Choose: ")

    # QR for any link or text
    if choice == "1":
        text = input("Enter link or text: ")
        file = input("File name: ")
        img = qrcode.make(text)
        img.save(file + ".png")
        print("Saved:", file + ".png")

    # QR that saves a contact in the phone
    elif choice == "2":
        first = input("First name: ")
        last = input("Last name: ")
        phone = input("Phone: ")
        email = input("Email: ")

        full = first + " " + last
        card = ["BEGIN:VCARD", "VERSION:3.0"]
        card.append("N:" + last + ";" + first)
        card.append("FN:" + full)
        card.append("TEL:" + phone)
        card.append("EMAIL:" + email)
        card.append("END:VCARD")
        vcard = "\n".join(card)

        img = qrcode.make(vcard)
        img.save("contact_qr.png")
        print("Saved: contact_qr.png")

    # QR that connects to WiFi
    elif choice == "3":
        ssid = input("WiFi name: ")
        pw = input("WiFi password: ")

        wifi = "WIFI:T:WPA;S:" + ssid
        wifi = wifi + ";P:" + pw + ";;"

        img = qrcode.make(wifi)
        img.save("wifi_qr.png")
        print("Saved: wifi_qr.png")

    elif choice == "4":
        print("Bye!")
        break

    else:
        print("Wrong choice")