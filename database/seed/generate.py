import csv,datetime as dt,sys
from pathlib import Path
base=dt.date.fromisoformat(sys.argv[1] if len(sys.argv)>1 else '2027-01-04')
def save(name,fields,rows):
 with open(name+'.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(fields.split());w.writerows(rows)
roles=[('DEV','Python Developer','Engineering','GitHub','DEV101',16),('DATA','Data Analyst','Analytics','Power BI','DATA101',16),('AI','AI Engineer','Engineering','GitHub','AI101',32),('QA','QA Engineer','Quality','Jira','QA101',16),('HR','HR Executive','People Operations','HR Portal','HR101',8)]
names='Asha Bala Charu Dev Esha Farah Gokul Hari Indu Jai Kavi Leela Mani Nila Om Priya Ravi Sara Tara Vimal'.split()
hires=[]
for i in range(30):
 code,title,dept,*_=roles[i%5]
 hires.append([f'E{i+1:03}',names[i%20]+' '+['Raman','Iyer','Kumar','Das','Rao'][i//6],code,dept,['Remote','Hybrid','Office'][i%3],str(base+dt.timedelta(days=2+i//3)),f'M0{i%5+1}',f'hire{i+1}@example.com'])
save('employees','employee_id full_name role_code department work_mode joining_date manager_id email',hires)
save('roles','role_code job_title department', [x[:3] for x in roles])
save('managers','manager_id manager_name email',[[f'M0{i+1}',name,f'manager{i+1}@example.com'] for i,name in enumerate(['Anbu S','Bina K','Chitra P','David R','Elan J'])])
save('courses','course_id course_name active',[('SEC101','Security awareness',True)]+[(r[4],r[1]+' induction',True) for r in roles])
save('inventory','sku item ram_gb storage_gb available_qty',[('L8','Laptop',8,256,8),('L16','Laptop',16,512,20),('L32','Laptop',32,1024,6),('L64','Laptop',64,1024,2)])
matrix=[]
for code,title,dept,app,course,ram in roles:
 for task,system,item,dep in [('EMAIL','IT','Work email',''),('APP','IT',app,'EMAIL'),('DEVICE','Procurement',f'L{ram}',''),('SECURITY','LMS','SEC101','EMAIL'),('INDUCTION','LMS',course,'EMAIL')]:
  matrix.append([code,task,system,item,dep,'standard','v1'])
save('provisioning_matrix','role_code task_code system resource depends_on approval policy_version',matrix)
save('test_scenarios','employee_id simulate expected_result',[
('E001','Normal run','Five confirmed tasks then final HR review'),('E002','L16 out of stock for this test. Offer L32 with manager approval','Wait for approval before reserving alternative'),('E003','SEC101 fails once','4 of 5 confirmed. Retry only SEC101'),('E004','Repeat hire event','One case and one equipment reservation'),('E005','HR requests changes after all tasks succeed','Reopen flagged item and obtain fresh review'),('E006','Cancel before joining','Stop pending work and verify cleanup'),('E007','HR has not signed off','100 percent tasks complete but approval pending'),('E008','Change role before joining','Replan and invalidate affected approvals')])
assert len(set(x[0] for x in hires))==30 and len(matrix)==25
for h in hires:
 tasks=[x for x in matrix if x[0]==h[2]]
 assert len(tasks)==5 and all(not x[4] or x[4] in [y[1] for y in tasks] for x in tasks)
