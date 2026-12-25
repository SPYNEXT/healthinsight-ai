"""HealthInsight AI risk model: logistic regression in pure Python.
Trains on data/patients.csv, reports test AUC. Synthetic data only."""
import csv, math, os
BASE = os.path.join(os.path.dirname(__file__), "..")
def features(r):
    return [1, float(r["age"])/100, max(0,float(r["bmi"])-25)/10,
            max(0,float(r["systolic_bp"])-130)/50,
            max(0,float(r["glucose"])-140)/100,
            1 if r["department"]=="Emergency" else 0]
def sigmoid(z): return 1/(1+math.exp(-z))
def train(rows, epochs=800, lr=0.5):
    X=[features(r) for r in rows]; y=[int(r["readmitted_30d"]) for r in rows]
    w=[0.0]*6
    for _ in range(epochs):
        g=[0.0]*6
        for xi, yi in zip(X,y):
            p=sigmoid(sum(a*b for a,b in zip(w,xi)))
            for j in range(6): g[j]+=(p-yi)*xi[j]
        for j in range(6): w[j]-=lr*g[j]/len(X)
    return w
def auc(rows,w):
    pos=[sigmoid(sum(a*b for a,b in zip(w,features(r)))) for r in rows if int(r["readmitted_30d"])==1]
    neg=[sigmoid(sum(a*b for a,b in zip(w,features(r)))) for r in rows if int(r["readmitted_30d"])==0]
    wins=sum(1 for a in pos for b in neg if a>b)+0.5*sum(1 for a in pos for b in neg if a==b)
    return wins/(len(pos)*len(neg))
if __name__=="__main__":
    rows=list(csv.DictReader(open(os.path.join(BASE,"data/patients.csv"))))
    w=train(rows[:1600])
    print("Weights:",[round(x,4) for x in w])
    print("Test AUC:",round(auc(rows[1600:],w),3))
