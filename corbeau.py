import click
import requests
import phonenumbers
from phonenumbers import geocoder, carrier, timezone, PhoneNumberFormat, PhoneNumberType
class c:
        red = "\033[31m"
        black = "\033[30m"
        green = "\033[32m"
        yellow = "\033[33m"
        blue = "\033[34m"
        purple = "\033[35m"

@click.command()
@click.argument("target")
def main(target):
 try:
    print(c.green + r"""
   ______           __                    
  / ____/___  _____/ /_  ___  ____ ___  __
 / /   / __ \/ ___/ __ \/ _ \/ __ `/ / / /
/ /___/ /_/ / /  / /_/ /  __/ /_/ / /_/ / 
\____/\____/_/  /_.___/\___/\__,_/\__,_/  

    """)
    
    lookup = requests.get("http://phone-number-api.com/json/", timeout=10, params={"number": target})
    lookup.raise_for_status()
    response = lookup.json()
    phonenumbers_target = phonenumbers.parse(target, None)
    infos = f"""
    ===== [*] PHONE-NUMBER-API.COM =====
    Number Type: {response.get("numberType", "N/A")}
    Number Validity: {response.get("numberValid", "N/A")}
    E164 Format: {response.get("formatE164", "N/A")}
    National Format: {response.get("formatNational", "N/A")}
    International Format: {response.get("formatInternational", "N/A")}
    Carrier: {response.get("carrier", "N/A")}
    Country: {response.get("countryName", "N/A")}
    Region: {response.get("regionName", "N/A")}
    Timezone: {response.get("timezone", "N/A")}
    Location: {response.get("city", "N/A")}

    ===== [*] LOCAL LOOKUP =====
    Number Type: {PhoneNumberType.to_string(phonenumbers.number_type(phonenumbers_target))}
    Number Validity: {phonenumbers.is_valid_number(phonenumbers_target)}
    E164 Format: {phonenumbers.format_number(phonenumbers_target, PhoneNumberFormat.E164)}
    National Format: {phonenumbers.format_number(phonenumbers_target, PhoneNumberFormat.NATIONAL)}
    International Format: {phonenumbers.format_number(phonenumbers_target, PhoneNumberFormat.INTERNATIONAL)}
    Carrier: {carrier.name_for_number(phonenumbers_target, None)}
    Country: {phonenumbers.region_code_for_number(phonenumbers_target)}
    Region: {geocoder.description_for_number(phonenumbers_target, None)}
    Timezone: {timezone.time_zones_for_number(phonenumbers_target)}
    
 
    """
    print(infos)
 except requests.exceptions.RequestException as e:
     print("[!] Error", e)
 except phonenumbers.NumberParseException as e:
     print("[!] Error", e)



if __name__ == "__main__":
    main()