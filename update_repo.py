import hashlib
import os
import zipfile

def main():
    parts = []

    # 1. Lägg till repository.algi/addon.xml och packa repository.algi-1.0.0.zip
    repo_xml_path = os.path.join("repository.algi", "addon.xml")
    with open(repo_xml_path, "r", encoding="utf-8") as f:
        repo_xml = f.read().split("?>", 1)[-1].strip()
        parts.append(repo_xml)

    with zipfile.ZipFile("repository.algi-1.0.0.zip", "w", zipfile.ZIP_DEFLATED) as zr:
        zr.write(repo_xml_path, "repository.algi/addon.xml")

    # 2. Skanna alla andra undermappar efter zip-filer och plocka ut deras addon.xml
    for entry in sorted(os.listdir(".")):
        if entry == "repository.algi" or not os.path.isdir(entry) or entry.startswith("."):
            continue

        zip_files = sorted(f for f in os.listdir(entry) if f.endswith(".zip"))
        if not zip_files:
            continue

        # Tar den senaste zip-filen i mappen (t.ex. plugin.video.svtplay-0.8.3.zip)
        latest_zip = os.path.join(entry, zip_files[-1])
        with zipfile.ZipFile(latest_zip, "r") as z:
            addon_xml_path = f"{entry}/addon.xml"
            content = z.read(addon_xml_path).decode("utf-8")
            parts.append(content.split("?>", 1)[-1].strip())
            print(f"Lade till: {latest_zip}")

    # 3. Skriv addons.xml och addons.xml.md5
    xml_out = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        "<addons>\n"
        + "\n".join(parts)
        + "\n</addons>\n"
    )

    with open("addons.xml", "w", encoding="utf-8", newline="\n") as f:
        f.write(xml_out)

    md5_hash = hashlib.md5(xml_out.encode("utf-8")).hexdigest()
    with open("addons.xml.md5", "w", encoding="utf-8", newline="\n") as f:
        f.write(md5_hash)

    print(f"Klart! addons.xml, addons.xml.md5 (MD5: {md5_hash}) och repository.algi-1.0.0.zip skapade.")

if __name__ == "__main__":
    main()