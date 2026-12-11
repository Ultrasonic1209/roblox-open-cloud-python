from enum import StrEnum


class HeadShape(StrEnum):
    BLOCKHEAD = "Blockhead"
    CHEEKS = "Cheeks"
    CHISELED = "Chiseled"
    CLASSICFEMALEV2 = "ClassicFemaleV2"
    CLASSICMALEV2 = "ClassicMaleV2"
    COOLTHING = "CoolThing"
    DEFAULT = "Default"
    ERASERHEAD = "EraserHead"
    FATHEAD = "FatHead"
    FLATTOP = "FlatTop"
    GOLDENKORBLOXGENERAL = "GoldenKorbloxGeneral"
    GOLDENMRROBOT = "GoldenMrRobot"
    INVALID = "Invalid"
    KNIGHTOFCHIVALRY = "KnightOfChivalry"
    KNIGHTOFCOURAGE = "KnightOfCourage"
    MANHEAD = "ManHead"
    MERCILESSNINJA = "MercilessNinja"
    MRTOILET = "MrToilet"
    NARROW = "Narrow"
    NEOCLASSICFEMALEV2 = "NeoClassicFemaleV2"
    NEOCLASSICMALEV2 = "NeoClassicMaleV2"
    PARAGON = "Paragon"
    PEABRAIN = "Peabrain"
    PERFECTION = "Perfection"
    ROLL = "Roll"
    ROUNDY = "Roundy"
    ROXBOX = "RoxBox"
    STRONGJAW = "StrongJaw"
    THEENGINEER = "TheEngineer"
    TRIM = "Trim"
    WOMANHEAD = "WomanHead"

    def __str__(self) -> str:
        return str(self.value)
