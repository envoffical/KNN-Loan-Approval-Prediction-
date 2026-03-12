import pickle
from django.shortcuts import render

model = pickle.load(open('loanapp/model/knn_model.pkl','rb'))
scaler = pickle.load(open('loanapp/model/scaler.pkl','rb'))

def index(request):
    prediction=None
    if request.method=='POST':
        data=[int(request.POST.get('salary')),
              int(request.POST.get('creditscore')),
              int(request.POST.get('age')),
              int(request.POST.get('loanamount')),
              int(request.POST.get('experience')),
              int(request.POST.get('dependents'))]
        data_scaled=scaler.transform([data])
        result=model.predict(data_scaled)[0]
        prediction='Loan Approved' if result==1 else 'Loan Rejected'
    return render(request,'index.html',{'prediction':prediction})
