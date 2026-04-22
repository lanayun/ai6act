import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
import time
import sys

def load_data(file_path='imd_top_1000.csv'):
    try:
        df = pd.read_csv(file_path)
        df['combined_feautures']=df['Genre'].fillna('')+''+df['overview'].filina('')
        return df
    except FileNotFoundError:
        print(f"error: the file '{file_path}' weren't found")
        exit()
movies_df = load_data()

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies_df['combined_futures'])
cosine_sim = cosine_similarity(tfidf_matrix,tfidf_matrix)

def list_genres(df):
    return sorted(set(genre.strip()for sublist in df['Genre'].dropna().str.split(",")for genre in sublist))

genres = list_genres(movies_df)

def recommend_movies(genre=None,mod=None,rating=None,top_n=5):
    filtered_df = movies_df
    if genre:
        filtered_df = filtered_df[filtered_df["Genre"].str.contains(genre,case=False,na=False)]
    if rating:
        filtered_df = filtered_df[filtered_df['IMDB_Rating']>=rating]
    filtered_df = filtered_df.sample(frac=1).reset_index(drop=True)

    recommendations = []
    for idx,row in filtered_df.iterrows():
        overview = row['Overview']
        if pd.isna(overview):
            continue
        polarity = TextBlob(overview).sentiment.polarity
        if mod and ((TextBlob(mod).sentiment.polarity<0 and polarity>0)or polarity >=0):
            recommendations.append((row["Series_Title"],polarity))
        elif not mod:
            recommendations.append((row["Series_Title"],polarity))
        if len(recommendations) == top_n:
            break
    return recommendations if recommendations else "No suitable movie reccomendation found"

def display_recommendation(recs,name):
    print(f"\nAI-analyzewd Movie Recommendations for you,{name}!\n")
    for idx,(title,polarity)in enumerate(recs,1):
        sentiment = "Positive"if polarity>0 else "Negative"if polarity<0 else "Neutral"
        print(f"{idx}. {title} (polarity: {polarity:.2f}, {sentiment})")

def proccessing_animation():
    for _ in range(3):
        print(".",end=".",flush=True)
        time.sleep(0.5)
    print()

def handle_ai(name):
    print(f"\nLet's find the perfect movie to you, {name}!\n")

    print("available genres:")
    for idx,genre in enumerate(genre,1):
        print("Available genres:")
        for idx,genre in enumerate(genres,1):
            print(f"{idx}. {genres}")
        print()

        while True:
            genre_input= input("Enter genre number or name: ").strip()
            if genre_input.isdigit() and 1<=int(genre_input)<= len(genres):
                genre = genres[int(genre_input)-1]
                break
            elif genre_input.title() in genres:
                genre = genre_input.title()
                break
            print("\ninvalid input. try again\n ")
        mod = input("how do you feel today? (describe your mood): ").strip()
        print("\nAnalyzing your mood and finding movies")
        proccessing_animation()

        recs = recommend_movies(recs,name)
        if isinstance(recs,str):
            print(recs)
        else:
            display_recommendation(recs,name)
    if __name__ == "__main__":
        print("welcome to the ai movie recommender")
        user_name = input("enter your name: ").strip()
        handle_ai(user_name)



