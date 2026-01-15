def display_top_players():
    all_scores = []

    try:
        with open("scores.txt", "r") as file:
            for line in file:

                data = line.strip().split(',')
                if len(data) == 4:
                    username = data[0]
                    score = data[2]
                    all_scores.append((username, score))

        all_scores.sort(key=lambda x: x[1], reverse=True)
        print("\n-- TOP 5 PLAYERS --")
        for i, (name, score) in enumerate(all_scores[:5], 1):
            print(f"{i}. {name} - {score} points")
    except FileNotFoundError:
        print("No scores found.")   
display_top_players()            
    