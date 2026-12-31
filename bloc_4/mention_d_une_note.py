def mention(note):
        if note < 0 or note > 20:
            return "Note invalid"
        if note >= 16:
            return "Tres bien"
        elif note >= 14:
            return "Bien"
        elif note >= 12:
            return "Assey bien"
        elif note >= 10:
            return "Passable"
        elif note < 10:
            return "Non admis"

print(mention(16))

