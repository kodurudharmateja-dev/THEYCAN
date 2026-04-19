def compute_score(rating, reviews):
    rating_score = (rating / 5) * 100
    review_boost = min(reviews / 100, 20)
    return round(min(100, rating_score + review_boost), 2)