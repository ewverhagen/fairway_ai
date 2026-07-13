from fairway_ai.html_round import HTMLRoundParser


parser = HTMLRoundParser()


data = parser.parse(
    "/Users/EwV/fairway-ai/data/html/334875.html"
)


print("HOLES")

for hole in data.holes:

    print(
        hole.hole,
        hole.par,
        hole.score,
        hole.putts
    )


print()

print(
    "SHOTS:",
    len(data.shots)
)


for shot in data.shots[:5]:

    print(
        shot["holeNum"],
        shot["club"],
        shot["distance"]
    )
