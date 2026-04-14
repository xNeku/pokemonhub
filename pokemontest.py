import rubymarshal.reader
import os

# --- TU RUTA ---
SAVE_FILE_PATH = r"C:\Users\nicog\Saved Games\Pokemon Z\Game.rxdata"

def espiar_ataques():
    if not os.path.exists(SAVE_FILE_PATH):
        print("❌ Archivo no encontrado.")
        return

    print("🕵️‍♂️ INICIANDO AUTOPSIA DE ATAQUES...\n")
    
    try:
        with open(SAVE_FILE_PATH, "rb") as f:
            data = rubymarshal.reader.load(f)
            
            # Buscar party
            party = None
            if hasattr(data, "attributes") and "@party" in data.attributes:
                party = data.attributes["@party"]
            elif isinstance(data, list):
                for obj in data:
                    if hasattr(obj, "attributes") and "@party" in obj.attributes:
                        party = obj.attributes["@party"]
                        break
            
            if not party:
                print("💀 No encuentro el equipo.")
                return

            # ANALIZAR EL PRIMER POKÉMON
            p1 = party[0]
            attrs = p1.attributes
            mote = attrs.get('@name', b'???')
            
            print(f"🔹 POKÉMON: {mote}")
            print("--------------------------------------------------")
            
            moves = attrs.get("@moves", [])
            print(f"Tiene {len(moves)} ataques registrados:\n")
            
            for i, m in enumerate(moves):
                if hasattr(m, "attributes"):
                    mid = m.attributes.get("@id", "N/A")
                    pp = m.attributes.get("@pp", "N/A")
                    print(f"   ⚔️ ATAQUE #{i+1}: ID INTERNO = {mid} (PP: {pp})")
                else:
                    print(f"   ⚔️ ATAQUE #{i+1}: Error de lectura")

            print("\n--------------------------------------------------")
            print("⚠️ TAREA PARA EL USUARIO:")
            print("Por favor, mira dentro del juego qué ataques tiene este Pokémon")
            print("y compáralos con los IDs que han salido arriba.")

    except Exception as e:
        print(f"💥 ERROR: {e}")

if __name__ == "__main__":
    espiar_ataques()