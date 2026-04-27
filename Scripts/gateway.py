
from kafka import KafkaProducer
import json
import datetime
import pandas as pd
from time import sleep



def data_to_kafka(nb=10,n=5): 
                                                       

        #create kafka producer
    producer = KafkaProducer(bootstrap_servers= 'localhost:9092',
                       value_serializer=lambda v: json.dumps(v).encode('utf-8'))
  
   
    data= pd.read_csv('../Data/sensors.csv',sep=',').iloc[:nb,:]
    print(data)
    for  i in data.index :
        X= data.iloc[[i],:]
        #print(X.columns)
        if 'temperature' in X.columns:              
            type_record= X.loc[i,'temperature']
            
            #X= X.drop('temperature',axis=1)
                                ## type_record is a variable that identify the label of each record read.
        
        
            if type_record>39:
            
                topic_name = "fire"  
            else:                              ## The kafka Topic is specified based on the type_record value(1 or 0)

                topic_name= "normal"
            
        
            doc= X.to_dict('records')[0]
            doc['date']=str(datetime.datetime.now().date())
            doc['time']=str(datetime.datetime.now().time())[:5]
            doc['Sensor_ID'] = i+1
            producer.send(topic_name,doc)
            
            print("this data is urgent !!!" if type_record>39 else "this data is normal")
            
            sleep(n)
            producer.flush()


                                                	
data_to_kafka(nb=6) ## Read 6 inputs from data source file
