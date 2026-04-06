def phone_book_menu():
    while True:
        print("\n📒 PHONE BOOK")
        print("1. Search")
        print("2. Service Nos.1")
        print("3. Add name")
        print("4. Erase")
        print("5. Edit")
        print("6. Assign tone")
        print("7.Send b'card")
        print("8. options")
        print("9.Speed dial")
        print("10.Voice tegs")
        print("11.Back")

        print()
        choice = input("Select option: ")
        print()

        match choice:
            case "1":
                print("🔍 Searching contact...")
            case "2":
                print("➕ Adding new contact...")
            case "3":
                print("✏ Editing contact...")
            case "4":
                print("🗑 Deleting contact...")
            case "5":
                print("4g service...")
            case "6":
                print("Tone 1...")
                print("\nTone 2...")
            case "7":
                print("sending card...")
            case "8":
                print("Type of view...")    
                print("\n Memory status:12gd")
            case "9":
                print("Fast dial Activated...")
            case"10":
                print("changing Voice tag...")  
            case"11":
                break
            case _: 
                print()
                print("Invalid option")
                print()      


def messages_menu():
    while True:
        print("\n💬 MESSAGES")
        print("1. Write message")
        print("2. Inbox")
        print("3. Outbox")
        print("4.picture messages")
        print("5.Template")
        print("6.smileys")
        print("7.Message settings")
        print("8. Back")

        print()
        choice = input("Select option: ")
        print()

        match choice:
            case "1":
                print("✍ Writing message...")
            case "2":
                print("📥 Opening inbox...")
            case "3":
                print("📤 Opening outbox...")
            case "4":
                print("viewing message...")
            case "5":
                print("opening template...")   
            case "6":
                print("😀")
            case "7":
                message_settings_meun()         

                break
            case _:
                print()
                print("Invalid option")
                print()

def message_settings_meun():
    while True:
        print("\n MESSAGE SETTINGS")
        print("1. set 1")
        print("2. common")
        print("3. Back")      

        choice = input("select option")

        match choice:
            case"1":
               set1_menu()     
            case"2":
                common_menu()
            case"3":    
                break
            case _:
                print("Invalid option")


def set1_menu():
    while True:
        print("\n SET 1")
        print("1.Message centre number")
        print("2.Message sent as")
        print("3.Message validity")
        print("4.Back")

        choice = input("select option:")

        match choice:
            case "1":
                print("setting message centre number...")
            case"2":
                print("selecting message type...")  
            case"3":
                print("setting message validity...")
            case"4":
                break
            case _:
                print("Invalid option")


def common_menu():
    while True:
        print("\n COMMON SETTINGS")
        print("1.Delivery reports")
        print("2.Reply via same centre")
        print("3.Character support")
        print("4.Back")          

        choice = input("select option: " )

        match choice:
            case"1":
                print("Delivery report activated...")
            case"2":
                print("Reply via same centre set...")
            case"3":
                print("character support changed...")
            case"4":
                break
            case _:
                print("Invalid option")

        
                    

def call_register_menu():
    while True:
        print("\n📞 CALL REGISTER")
        print("1. Missed calls")
        print("2. Received calls")
        print("3. Dialed numbers")
        print("4. Erase recent call lists")
        print("5.Show call duration")
        print("6.Show call costs")
        print("7.Call cost settings")
        print("8.prepaid credit")
        print("9.Back")

        choice = input("select option:")

        match choice:
            case "1":
                print("showing missed calls...")
            case "2":
                print("showing received calls...")
            case"3":
                print("showing dialed number...")
            case"4":
                print("Erasing recent call lists...")
            case"5":
                call_duration_menu()
            case"6":
                call_cost_menu()   
            case"7":
                call_cost_settings_menu()
            case"8":
                print("checking prepaid credit...")
            case"9":
                break
            case _:
                print("Invalid potion")

def call_duration_menu():
        while True:
            print("\n SHOW CALL DURATION")
            print("1.Last calls duration")
            print("2.All calls duration")
            print("3.Received calls duration")
            print("4. Dialed calls duration")
            print("5.clear timers")
            print("6. Back")    

            choice = input("select option:")

            match choice:
                case"1":
                    print("Last call duration:2 minutes")
                case"2":
                    print("All calls duraction:20 minutes")
                case"3":       
                    print("Received calls duration:10 minutes")
                case"4":
                    print("Dialed calls duration:20 minutes")
                case"5":
                    print("Timers cleared")
                case"6":
                   break
                case _:
                    print("Invalid option")


def call_cost_menu():
         while True:
             print("\n SHOW CALL COSTS")
             print("1.Last call cost")
             print("2.All calls cost") 
             print("3.Clear counters")
             print("4.Back")

             choice = input("Select option:")

             match choice:
                case "1":
                     print("Last call cost: $1")
                case "2":
                     print("All calls cost: $10")
                case "3":
                     print("Counters cleared")
                case "4":
                     break
                case _:
                     print("Invalid option")

         
def call_cost_settings_menu():
    while True:
        print("\n CALL cost SETTINGS")   
        print("1.call cost limit")
        print("2.show costs in")
        print("3.Back")

        choice = input("select option:")

        match choice:
            case "1":
                print("setting call cost limit")
            case "2":
                print("Changing cost disaplay...")
            case "3":
                break
            case _:
                  print("Invalid option")


def tones_menu():
    while True:
        print("\n TONES")
        print("1.Ringing tone")
        print("2.Ringing volume")
        print("3.Incoming call alert")
        print("4.Composer")
        print("5.Message alert tone")
        print("6.Keypad tones")
        print("7.Warning and game tones")
        print("8.Vibrating alert")
        print("9.screen saver")
        print("10.back")          

        choice = input("Select option: ")

        match choice:
            case "1":
                print("📳 Selecting ringing tone...")
            case "2":
                print("🔊 Adjusting volume...")
            case "3":
                print("📞 Setting call alert...")
            case "4":
                print("🎼 Opening composer...")
            case "5":
                print("✉ Setting message tone...")
            case "6":
                print("⌨ Keypad tone changed...")
            case "7":
                print("⚠ Warning tones set...")
            case "8":
                print("📳 Vibrating alert activated...")
            case "9":
                print("🖼 Screen saver set...")
            case "10":
                break
            case _:
                print("Invalid option")


def settings_menu():
    while True:
        print("\n⚙ SETTINGS")
        print("1. Call settings")
        print("2. Phone settings")
        print("3. Security settings")
        print("4. Restore factory settings")
        print("5. Back")

        choice = input("Select option: ")

        match choice:
            case "1":
                print("📞 Opening call settings...")
            case "2":
                print("📱 Opening phone settings...")
            case "3":
                print("🔐 Opening security settings...")
            case "4":
                print("♻ Restoring factory settings...")
            case "5":
                break
            case _:
                print("Invalid option")


def games_menu():
    while True:
        print("\n🎮 GAMES")
        print("1. Snake")
        print("2. Space Impact")
        print("3. Bantumi")
        print("4. Back")

        choice = input("Select option: ")

        match choice:
            case "1":
                print("🐍 Starting Snake...")
            case "2":
                print("🚀 Starting Space Impact...")
            case "3":
                print("🎲 Starting Bantumi...")
            case "4":
                break
            case _:
                print("Invalid option")


def calculator_menu():
    while True:
        print("\n🧮 CALCULATOR")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Back")

        choice = input("Select option: ")

        if choice == "5":
            break

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        match choice:
            case "1":
                print("Result:", a + b)
            case "2":
                print("Result:", a - b)
            case "3":
                print("Result:", a * b)
            case "4":
                print("Result:", a / b)
            case _:
                print("Invalid option")


def clock_menu():
    while True:
        print("\n⏰ CLOCK")
        print("1. Alarm clock")
        print("2. Clock settings")
        print("3. Date setting")
        print("4. Stopwatch")
        print("5. Countdown timer")
        print("6. Back")

        choice = input("Select option: ")

        match choice:
            case "1":
                print("⏰ Alarm set...")
            case "2":
                print("🕒 Adjusting clock...")
            case "3":
                print("📅 Setting date...")
            case "4":
                print("⏱ Stopwatch started...")
            case "5":
                print("⏳ Countdown timer started...")
            case "6":
                break
            case _:
                print("Invalid option")

def main_menu():
            while True:
                print("\n====== MAIN MENU ======")
                print("1. Phone Book")
                print("2. Messages")
                print("3. Chat")
                print("4. Call Register")
                print("5. Tones")
                print("6. Settings")
                print("7. Games")
                print("8. Calculator")
                print("9. Clock")
                print("10. Exit")

                choice = input("Choose option: ")

                match choice:
                    case "1":
                        phone_book_menu()
                    case "2":
                        messages_menu()
                    case "3":
                        print("💬 Opening chat...")
                    case "4":
                        call_register_menu()
                    case "5":
                        tones_menu()
                    case "6":
                        settings_menu()
                    case "7":
                        games_menu()
                    case "8":
                        calculator_menu()
                    case "9":
                        clock_menu()
                    case "10":
                        print("👋 Goodbye!")
                        break
                    case _:
                        print("Invalid option")

main_menu()