import phonenumbers
from phonenumbers import geocoder, carrier, timezone

def track_phone_number(phone_number_str):
    try:
        # Parse the phone number
        parsed_number = phonenumbers.parse(phone_number_str)

        # Validate the number
        if not phonenumbers.is_valid_number(parsed_number):
            print(f"'{phone_number_str}' is not a valid phone number.")
            return

        region = geocoder.description_for_number(parsed_number, "en")
        
        service_provider = carrier.name_for_number(parsed_number, "en")
        
        # Timezone
        time_zones = timezone.time_zones_for_number(parsed_number)

        # Print the results
        print("\n--- Phone Number Information ---")
        print(f"Number: {phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
        print(f"Valid: Yes")
        print(f"Location: {region}")
        print(f"Carrier: {service_provider}")
        print(f"Timezones: {', '.join(time_zones)}")
        print("--------------------------------")

    except phonenumbers.NumberParseException as e:
        print(f"Error parsing number: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("Phone Number Tracker")
    print("Enter a phone number with country code (e.g., +1 415 555 2671)")
    user_input = input("Enter Phone Number: ")
    track_phone_number(user_input)
