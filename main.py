import sys

appListPath = input("Enter your AppList path with the archive name: ");

if appListPath.upper == "N":
    sys.exit();

dlcCode = "";

while dlcCode != "N":
    try:
        dlcCode = input("Enter the DLC ID: ");

        if dlcCode.upper() == "N":
            break;

        with open(appListPath, "w") as archive:
            archive.write(dlcCode);
        appListPath = input("Enter your AppList path with the archive name: ");
    except Exception as e:
        print("Error: ", e);
