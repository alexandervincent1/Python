import os
import time
def hämta_giltigt_nummer(prompt, felmeddelande):
    
    while True:
        try:
            nummer = float(input(prompt))
            if nummer > 0:
                return nummer
            else:
                print(felmeddelande)
        except ValueError:
            print("Vänligen skriv in ett nummer, inte bokstäver.\n")

def bmi(längd, vikt):
    längd_i_meter = längd / 100
    return vikt / (längd_i_meter ** 2)



while True:
    längd = hämta_giltigt_nummer("\nSkriv in din längd i cm: ", "Längden kan inte vara 0 eller mindre. Försök igen.\n")
    vikt = hämta_giltigt_nummer("\nSkriv in din vikt i kg: ", "Vikten kan inte vara 0 eller mindre. Försök igen.\n")
    os.system('clear')
    bmi_värde = bmi(längd, vikt)
    print(f"\nDitt BMI är: {bmi_värde:.2f}")
    if bmi_värde < 18.5:
        print("Ditt BMI tyder på undervikt.")
    elif bmi_värde < 25:
        print("Ditt BMI tyder på normalvikt.")
    else:
        print("Ditt BMI tyder på övervikt.")
    time.sleep(5)
    os.system('clear')
    
    val = input("\n1. Avsluta programmet. 2. Börja om.\n")
    if val == "1":
        break
    elif val == "2":
        continue
    else:
        os.system('clear')
        print("Ogiltigt val, programmet avslutas.\n")
        
        break
    


