LABORATORIO 1B  

 

VALENTINA DÍAZ LOBATÓN
FERGIE MONTERO HERNANDEZ 
SANTIAGO BOTERO DORADO



BREYNER POSSO BAUTISTA
UNIVERSIDAD AUTONOMA DE OCCIDENTE FACULTAD DE INGENIERIA   
PROGRAMA INGENIERIA DE DATOS E INTELIGENCIA ARTIFICIAL
SANTIAGO DE CALI
2026

1. BUSINESS PROBLEM ANALYSIS
1.1 What business problem is the company trying to solve?
The company's primary business problem is the lack of an efficient way to manage, consolidate, and 
analyze its sales information. Currently, managers have to review spreadsheets to understand what is 
happening across their stores, which makes it difficult to obtain a clear overview of sales performance 
and delays decision-making.
The company needs access to relevant sales information, such as total sales, product and category per-
formance, and results by store and region.
1.2 Why is this problem important for the organization?
 This problem is important because the organization needs to respond quickly to changes in sales per-
formance to make timely business decisions. Without clear and accessible information, it becomes diffi-
cult to identify problems, recognize business opportunities, and take appropriate actions. This shows 
that timely access to sales information is important because it allows the organization to detect changes 
in product performance and respond with appropriate business actions.
1.3 Who are the main stakeholders that will benefit from the proposed analytical solution?
Based on the client's description, the main stakeholders are:
Regional managers, who need to monitor the performance of the stores under their responsibility.
Other managers, who need to analyze sales trends, compare results across different periods, and review 
sales performance.
The marketing team, which need to identify which stores are meeting their targets and which are not 
adjusting marketing campaigns.
1.4 What decisions could managers make using the requested information?
Based on the information requested by the client, managers could make decisions such as:
*	Launch promotional campaigns when they detect a significant decrease in sales for specific 
products.
*	Compare the performance of different regions or stores to identify high-performing and under-
performing locations.
*	Analyze sales trends over time and compare current performance with previous periods, such as 
the previous month or year.
*	Identify which stores are meeting their targets and take corrective actions for those that are 
not.
*	Evaluate product and category performance to identify areas that may require commercial at-
tention.
These decisions are supported by the client's request to analyze sales by product category, region, store, 
and time.
1.5 What information is missing from the client's description? What additional questions would you ask 
during the meeting?
 Based solely on the meeting transcript, several important aspects remain undefined: Whether the com-
pany currently has a management system that stores and manages sales, product, and inventory infor-
mation. Which sales metrics are considered the "important sales numbers." How the company defines 
whether a store meets its sales targets. What information is contained in the promotions system and 
how it relates to the sales database. What level of detail is required when analyzing sales information, 
such as product, category, store, or region. What types of reports users need to download and how they 
intend to use them.
The existence of a management system is particularly important to clarify because the client mentions 
that most of the information is already stored in the sales database, while some promotions data comes 
from another system. 
1.	Does the company currently have a management system that allows it to manage and analyze 
sales information by product, category, store, and region?
2.	Which sales metrics do you consider the most important for evaluating business performance?
3.	How do you determine whether a store is meeting its sales targets?
4.	What information is stored in the promotions system, and how is it related to the sales data-
base?
5.	What level of detail do you require when analyzing sales data (product, category, store, or re-
gion)?
6.	What types of reports should users be able to download, and how frequently will they be used?
2.BUSINESS OBJECTIVES
Table 1 
business objective
Business Goal
Why is it Important?
Support strategic decision-making through 
sales analysis
Allows managers to make informed decisions based 
on data
Improve efficiency in analyzing sales infor-
mation.
Currently, managers must go through spreadsheets, 
which is time-consuming and makes analysis difficult
Monitor the performance of stores and re-
gions.
Makes it easier to identify which ones are doing well 
and which need attention.
Quickly detect changes in product sales.
Let’s the team react in time with promotions or other 
business strategies.
Analyze sales trends over time.
Helps compare performance across different periods 
and assess business growth
Evaluate store goal achievement.
Allow the marketing team to adjust campaigns and 
improve business results.
Present sales information clearly and acces-
sible for different types of users.
Makes it easy for even users with little tech experi-
ence to interpret the information and use it to make 
decisions.

3. ANALYTICAL QUESTIONS
Table 2 
Analytical questions table
Business Question
Information Required
What are the company's total sales?
Total sales by day, week, month, or year.
Which product categories are performing the 
best?  
Sales revenue and units sold by product category.
Which product categories are underperforming?
Sales by category and historical sales data for 
comparison.
Which products have experienced a significant 
drop in sales?
Historical sales data by product.
How are sales distributed across different re-
gions?
Sales data grouped by region.
ow are sales distributed across different stores?   
Sales data grouped by store.
How do sales change over time (daily, weekly, 
monthly)?
Historical sales data by date.
How do current sales compare with the previous 
month or previous year?
Historical sales data for different time periods.
Which stores are meeting their sales targets?
Store sales performance and sales targets.  
What are the sales trends for each product cate-
gory?     
Historical sales data by category over time.
Which promotions have the greatest impact on 
sales performance?  
Promotion data is integrated with sales transac-
tions.
Which regions show the highest sales growth 
over time?
Historical sales data by region.
Which stores require immediate attention due to 
poor performance?
Current sales, historical sales, and sales targets by 
store.
Which products should be promoted because of 
declining sales?
Product sales history and promotion records.
Are there significant performance differences 
between regions or stores?
Comparative sales data by region, store, and time 
period.   

4. FUNCTIONAL REQUIREMENTS
Display a dashboard containing the main sales performance indicators.
F1    Display a dashboard for regional managers upon login.
F2    Display total sales.
F3    Display the best-performing categories.
F4    Display the underperforming categories.
F5    Allow filtering of information by region.
F6    Allow filtering of information by store.
F7    Display daily sales trends.
F8    Display weekly sales trends.
F9    Compare sales to the previous month.
F10    Compare sales to the same period last year.
F11    Show which stores are meeting their targets.
F12    Show which stores are not meeting their targets.
F13    Allow reports to be downloaded.
F14    Allow users to drill down from general metrics to detailed information.
F15    Clearly display key sales metrics.
F16    Display inventory information to support sales analysis
5. NON-FUNCTIONAL REQUIREMENTS
   NF1 The system must be efficient and reduce the need to review spreadsheets.                                                    
   NF2 The dashboard must have fast response times to display information immediately after logging 
in.
   NF3 The interface must be intuitive and easy to use, without complex menus.                                                                
   NF4 The system must be accessible from mobile devices (responsive design).                                                        
   NF5 The information on the dashboard must be updated daily.                                                                          
   NF6 Access to information must be based on the user’s role (regional managers and marketing 
team).
7.	DATA REQUIREMENTS
D1 Sales data from the sales database.                                                         
D2 Product data.                                                                                                  
D3 Product category data.                                                                                    
D4 Inventory level data.                                                                                      
D5 Promotion data from an external system.                                                             
D6 Store data.                                                                                                
D7  Regional data.                                                                                               
D8  Date data for temporal analysis and historical comparisons.                                                   
D9  Sales target data by store. *(Source to be confirmed with the client).                       
D10 Integration between the sales database and the promotions system.                                           
D11 Definition of a data update frequency (daily, with an assessment of real-time feasibil-
ity).

8.	USER STORIES
Table 4 
Users stories tables
Information Needed
Data Required
Possible Source
Why Is It Needed?
Total sales
Sales transactions 
(date, amount, quanti-
ty)
Sales database / Point-
of-Sale (POS) system
Allows total sales to be 
calculated and overall 
performance to be 
evaluated.
Performance by cate-
gory
Sales by product + 
product category
Sales database + Prod-
uct catalog
Allows the identifica-
tion of which catego-
ries are performing 
better or worse
Sales trends
Sales trends
Sales database
Allows the analysis of 
daily, weekly, monthly, 
and yearly sales behav-
ior.
Comparison with previ-
ous periods
Historical sales data 
from previous months 
and years
Historical sales data-
base
Allows current perfor-
mance to be compared 
with previous periods.
Performance by region
Store information + 
region + sales
Sales database + Store 
database
Allows the performance 
of each region to be 
analyzed.
Performance by store
Store identifier + sales
Sales database
Allows performance to 
be compared across 
stores.
Target achievement
Sales targets by store + 
actual sales
Sales target manage-
ment system / Sales 
database
Allows the identifica-
tion of which stores are 
meeting or failing to 
meet their targets.
Promotion impact
Promotion information 
+ sales during the pro-
motion
Promotions system + 
Sales database
Allows the effective-
ness of promotional 
campaigns to be evalu-
ated.
Inventory status
Available inventory by 
product
Inventory system
Helps relate sales to 
product availability and 
identify potential 
shortages.
Downloadable reports
Consolidated sales, 
store, category, and 
target data
Data warehouse or 
integrated database
Allow reports to be 
generated for analysis 
outside the dashboard.
7.1 Do all the required data come from a single source? Explain.
No. The client mentions that most of the data comes from the company's sales database; in fact, they 
also indicate that the information about promotions comes from another system. Therefore, the infor-
mation needed for the dashboard is distributed across multiple data sources..
7.2 What challenge does the organization face if the required information is distributed across multiple 
systems?
The most difficult part is integrating information from different systems to obtain a unified view of the 
business. Because the data is distributed, the organization must correctly combine sales and promotion-
al information to generate reliable analyses and support decision-making..
7.3 Can a dashboard answer these questions without integrating multiple data sources? Explain.
No. In the scenario described, the dashboard needs to integrate data from different sources to meet all 
business needs. If it used only one data source, the information would be incomplete, and the analyses 
would not be reliable enough to support decision-making..
8. KPIS
Table 5 
KPIS table
Business Objective
KPI
Support strategic decision-making through sales 
analytics
Total Sales     
Support strategic decision-making through sales 
analytics
Sales Growth (%)
Improve the efficiency of sales performance anal-
ysis.  
Daily Sales
Improve the efficiency of sales performance anal-
ysis
Weekly Sales
Monitor the performance of stores and regions.
Sales by Store
Monitor the performance of stores and regions
Sales by Region
Monitor the performance of stores and regions
Store Target
Detect products with declining sales as early as 
possible.
Product Sales Trend  
Detect products with declining sales as early as 
possible
Category Performance
Analyze sales trends over time.
Monthly Sales Growth (%)   
Evaluate whether stores are meeting business 
goals.  
Stores Meeting Sales Targets (%)
Measure the effectiveness of promotional strate-
gies. (Inferred)
Promotion Effectiveness
a.	Which KPIs require data from multiple systems?
The KPI that clearly requires data from multiple systems is Promotion Effectiveness. It combines sales 
data from the Sales Database with promotion information stored in the Promotions System. Integrating 
these two sources allows the company to evaluate whether promotions increase product sales and sup-
port better marketing decisions.

If the company stores sales targets in a separate system, Store Target Achievement (%) and Stores 
Meeting Sales Targets (%) could also require data integration. However, this is not explicitly stated in the 
case study.
b.	Which KPI would be the hardest to calculate? Why?
The most difficult KPI to calculate is Promotion Effectiveness.
This KPI requires:
Integrating data from multiple systems.
Matching promotion periods with sales transactions.
Comparing sales performance before, during, and after each promotion.
Accounting for different products, stores, and regions that may be affected by promotion.
Because it depends on multiple data sources and temporal analysis, it is more complex than KPIs that 
rely solely on sales data. 
9. DASHBOARD WIREFRAME
Figure 1 
dashboard wireframe
 


10.	REQUIREMENTS-TO-DATA MAPPING TABLE
Business Requirement
Data Source
Transformation Need-
ed
Expected Output
Display total sales
Sales Database / Point-
of-Sale (POS) System
Aggregate sales trans-
actions by date
Total sales displayed on 
the dashboard
Filter information by 
region
Sales Database + Store 
Database
Group and filter sales 
data by region
Sales information fil-
tered by region
Display product cate-
gory performance
Sales Database + Prod-
uct Catalog
Combine product sales 
with product catego-
ries and aggregate 
performance by cate-
gory
Category performance 
displayed
Identify product cate-
gories experiencing a 
significant decrease in 
sales
Sales Database + His-
torical Sales Database
Compare current cate-
gory sales with histori-
cal sales data
Categories with signifi-
cant sales decreases 
identified
Filter information by 
store
Sales Database + Store 
Database
Group and filter sales 
data using the store 
identifier
Sales information fil-
tered by store
Display daily sales 
trends
Sales Database
Organize sales transac-
tions by date and ag-
gregate daily sales
Daily sales trend
Display weekly sales 
trends
Sales Database
Organize sales transac-
tions by date and ag-
gregate weekly sales
Weekly sales trend
Compare sales results 
with the previous 
month
Historical Sales Data-
base
Compare current sales 
with sales from the 
previous month Com-
pare current sales with 
sales from the previous 
month
Monthly sales compari-
son
Compare sales results 
with the previous year
Historical Sales Data-
base
Compare current sales 
with sales from the 
previous year
Yearly sales compari-
son
Display which stores 
are meeting their sales 
targets
Sales Database + Sales 
Target Management 
System
Compare actual store 
sales with sales targets
Stores meeting their 
sales targets
Display which stores 
are not meeting their 
sales targets
Sales Database + Sales 
Target Management 
System
Compare actual store 
sales with sales targets
Stores not meeting 
their sales targets
Allow users to down-
load sales reports
Integrated Database / 
Data Warehouse
Consolidate sales, 
store, category, and 
target data
Downloadable sales 
reports
Allow users to drill 
down from general 
performance indicators 
to detailed information
Sales Database + Store 
Database + Product 
Catalog
Organize and relate 
data by sales, store, 
product, category, and 
region
Detailed information 
accessible from general 
indicators
Provide authenticated 
access to the dash-
board for regional 
managers
User profile infor-
mation
Apply user profiles and 
access requirements
Authenticated dash-
board access for re-
gional managers

11. AI PROMPTS
11.1 Question 1:
Estoy trabajando en una actividad de un curso de ETL enfocada en el análisis de requerimientos del ne-
gocio para una plataforma de analítica de ventas minoristas. Basándote exclusivamente en la informa-
ción proporcionada en el documento del laboratorio adjunto, ayúdame a resolver la Actividad 1 – Com-
prender el Problema del Negocio.
Responde las siguientes preguntas:
a. ¿Qué problema de negocio está intentando resolver la empresa?
b. ¿Por qué este problema es importante para la organización?
c. ¿Quiénes son los principales stakeholders que se beneficiarán de la solución analítica propuesta?
d. ¿Qué decisiones podrían tomar los gerentes utilizando la información solicitada?
e. ¿Qué información hace falta en la descripción del cliente y qué preguntas adicionales deberían hacer-
se durante la reunión?
Restricciones importantes: Utiliza únicamente la información proporcionada en el documento del labo-
ratorio. No introduzcas información externa ni realices suposiciones que no estén respaldadas por el 
texto. Justifica las respuestas mediante fragmentos específicos de la descripción del cliente cuando sea 
pertinente. Diferencia claramente entre el problema de negocio y una posible solución técnica. Utiliza 
un lenguaje claro, académico y apropiado para un trabajo de Ingeniería de Datos.
11.1 Question 2:
You are a Senior Business Analyst and Data Engineer.
Your role is to analyze a business case before proposing any technical solution. Do not immediately think 
about databases, ETL pipelines, dashboards, or implementation details. Instead, focus on understanding 
the business problem, identifying stakeholders, defining business objectives, eliciting analytical require-
ments, and translating business needs into data requirements.
While performing the analysis, assume that the client will not provide all the necessary information. 
Infer reasonable business requirements from the overall context, but never invent features that are 
unsupported by the scenario. Every inferred requirement must be logically justified by information ex-
plicitly mentioned in the case.
Follow these steps:
1. Business Problem Analysis
- Identify the business problem.
- Explain why it is important.
- Identify the stakeholders.
- Explain which business decisions they need to make.
- Identify missing information and propose additional questions for the client.
11.3 Question 3:
Identify the organization's business objectives.
Remember:
- Business objectives describe what the organization wants to achieve.
- Do NOT confuse objectives with technical solutions.
- Do NOT include dashboards, databases, ETL processes, reports, or mobile applications as objectives.
For every objective, explain why it is important.
11.4 Question 4,5,6,7:
hola. Necesito que me ayudes como si fueras un Ingeniero de Datos analizando un caso de negocio. Pri-
mero, necesito que me ayudes a recordar bien qué son los requerimientos funcionales, no funcionales y 
de datos así que explícame bien qué son, cómo se diferencian y cómo los detectas en una reunión. Des-
pués, revisa el siguiente escenario de un proyecto y saca cada uno de esos requerimientos bien organi-
zados. Además, incluye una sección con las preguntas que le harías al cliente para aclarar las dudas o 
vacíos que hayan quedado en la conversación.
Escenario:
Una empresa minorista (retail) necesita un dashboard de ventas para ayudar a los gerentes a tomar 
decisiones estratégicas. Como equipo de desarrollo, su tarea es trabajar con el cliente para comprender 
completamente sus necesidades.
Transcripción de la reunión con el cliente – Proyecto Dashboard de Ventas
"Bueno, esto es lo que estamos pensando... Tenemos todos estos datos de ventas que llegan todos los 
días desde nuestras tiendas: recibos, ventas de productos e inventario. Pero actualmente nuestros ge-
rentes tienen que revisar hojas de cálculo para entender qué está pasando. Eso simplemente no es efi-
ciente. Nos gustaría tener algo visual, quizá un dashboard, para que cuando un gerente regional inicie 
sesión pueda ver inmediatamente cómo están funcionando sus tiendas.
Queremos poder ver las ventas totales, obviamente, pero también qué categorías de productos están 
teniendo un buen desempeño y cuáles están teniendo dificultades. Por ejemplo, si las cafeteras dejan de 
venderse repentinamente, queremos saberlo lo antes posible para lanzar una promoción. Sería excelen-
te poder filtrar la información por región o incluso por tienda. Algunos gerentes también quieren ver 
tendencias en el tiempo, como datos diarios o semanales, para compararlos con el mes pasado o el año 
anterior.
Además, nuestro equipo de marketing necesita ver qué tiendas están cumpliendo sus metas y cuáles no, 
para poder ajustar sus campañas. También les gustaría poder descargar un informe. Ah, y algunos de 
nuestros gerentes no son muy expertos en tecnología, así que esto debe ser muy fácil de usar, sin me-
nús complicados. En cuanto a los datos, la mayoría ya está en nuestra base de datos de ventas, aunque 
creo que la información sobre promociones proviene de otro sistema. Tendremos que averiguar cómo 
combinar ambas fuentes.
Nos gustaría que el dashboard se actualizara diariamente. Sería increíble que fuera en tiempo real, aun-
que quizá eso sea demasiado complicado. No estamos seguros de qué tan difícil sería.
Además, el acceso desde dispositivos móviles sería una ventaja, ya que muchos gerentes viajan con fre-
cuencia.
En resumen:
Muéstrennos los números importantes de ventas de una forma clara, permítannos profundizar en los 
detalles cuando sea necesario y asegúrense de que funcione para personas con diferentes necesidades.
Pero sí... seguramente estoy olvidando algo. Probablemente ustedes tendrán más preguntas para ha-
cerme."
Recuerde: En proyectos reales, los clientes rara vez proporcionan requerimientos completos o perfec-
tamente estructurados. Una de las responsabilidades de un Ingeniero de Datos es identificar la informa-
ción faltante y hacer las preguntas correctas antes de proponer una solución técnica.
11.5 Question 8
Identify the main business users. Create User Stories using the format:
As a...
I want...
So that...
Ensure each story is directly connected to a business objective and one or more business questions.
Also create a table containing:
- User
- Decision to Make
- Information Needed
11.4 Question 9: 
You are a Senior UX/UI Designer and Business Intelligence Consultant.
Your task is to design a low-fidelity wireframe for a Sales Analytics Dashboard.
This is NOT a coding task.
Do NOT generate HTML, CSS, React, Power BI, Tableau, or Figma code.
Instead, create a professional dashboard mockup (wireframe) that clearly illustrates the layout and or-
ganization of the dashboard.
The dashboard is intended for a retail company whose managers need to monitor sales performance 
and make strategic decisions.
Business Objectives:
- Support strategic decision-making through sales analytics.
- Improve the efficiency of sales analysis.
- Monitor the performance of stores and regions.
- Detect products with declining sales.
- Analyze sales trends over time.
- Evaluate whether stores are meeting sales targets.
- Measure the effectiveness of promotions.
Target Users:
- Executive Managers
- Regional Managers
- Store Managers
- Marketing Managers
- Sales Managers
The dashboard should include the following KPIs:
- Total Sales
- Sales Growth (%)
- Daily Sales
- Weekly Sales
- Monthly Sales
- Sales by Store
- Sales by Region
- Store Target Achievement (%)
- Stores Meeting Sales Targets (%)
- Product Sales Trend
- Category Performance
- Promotion Effectiveness
Business Questions the dashboard should answer:
- What are the company's total sales?
- Which product categories perform the best?
- Which categories are underperforming?
- Which products have declining sales?
- Which stores perform the best?
- Which stores are below target?
- Which regions generate the highest sales?
- How have sales changed compared to previous periods?
- Which promotions have the greatest impact on sales?
- Which stores require immediate attention?
Dashboard Requirements:
Top Section:
- Dashboard title
- Last update date
- Global filters
Filters:
- Date Range
- Region
- Store
- Product Category
- Product
- Promotion
First Row:
Four KPI Cards
- Total Sales
- Sales Growth (%)
- Stores Meeting Target
- Promotion Effectiveness
Second Row:
- Sales Trend (Line Chart)
- Sales by Region (Bar Chart)
Third Row:
- Sales by Product Category (Horizontal Bar Chart)
- Top 10 Products (Bar Chart)
Fourth Row:
- Store Performance Table
Columns:
Store
Region
Sales
Target
Achievement %
Status
Fifth Row:
- Promotion Performance (Table or Bar Chart)
Right Side Panel:
Alerts
Examples:
- Products with declining sales
- Stores below target
- Categories requiring attention
Bottom Section:
Export Report button
Dashboard Last Refresh information
Design Requirements:
- Professional corporate dashboard
- Modern BI style similar to Power BI or Tableau
- Clean layout
- Clear visual hierarchy
- Blue and white color palette
- Minimalistic design
- Mobile-friendly layout
- Easy to understand for non-technical users
Output:
Generate a single dashboard wireframe image showing the complete layout.
12. AFTER COMPLETING THIS ACTIVITY, DO YOU THINK BUILDING A DASHBOARD IS THE FIRST 
STEP IN A DATA ENGINEERING PROJECT? EXPLAIN YOUR ANSWER.
I believe that building a dashboard is not the first step in a data engineering project. This activity made it 
clear that the process must begin with business analysis and an understanding of the actual problem the 
organization is seeking to solve. The dashboard is merely the tool through which users will visualize the 
information. For the dashboard to be reliable, useful, and effective in facilitating decision-making, it is 
first necessary to conduct a comprehensive analysis of the requirements, business needs, and available 
data sources. If the dashboard is developed without this preliminary analysis, it is likely to present in-
complete or incorrect information and, as a result, fail to meet the client’s actual needs or adequately 
support decision-making. 

