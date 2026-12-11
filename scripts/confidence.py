"""Bayesian confidence demo, A.L.I.E.N-G.O.D by RichKeyRick."""
def posterior(prior, likelihood_ratio):
    odds = prior/(1-prior)*likelihood_ratio
    return odds/(1+odds)
if __name__ == "__main__":
    print(round(posterior(0.30, 4), 3))
