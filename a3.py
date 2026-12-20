#a3-1-----------------------------------------------------------------------------------
DBI = {'db1': 'sql', 'db2': 'sqlite', 'db3': 'mysql'}
# a. Display db2 value
print(DBI['db2'])
# b. Replace mysql with pl/sql
DBI['db3'] = 'pl/sql'
print(DBI)
# c. Display list of keys
print(DBI.keys())
#a3-2--------------------------------------------------------------------------------
emp = {}
print("Size:", len(emp))
emp['name'] = input("Enter employee name: ")
emp['ID'] = input("Enter employee ID: ")
emp['dept'] = input("Enter department: ")
emp['place'] = input("Enter place: ")
for key in emp.keys():
    print(key, ":", emp[key])
#a3-3---------------------------------------------------------------------------------------
emp = ["e123,ram,sales,pune,1000",
       "e132,kumar,prod,bglore,3423",
       "e456,arun,prod,chennai,2456",
       "e544,vijay,hr,mumbai,6500"]
EMP = {}
for i in emp:
    data = i.split(',')
    EMP[data[0]] = data[1]
print(EMP)
print(EMP.items())
#a3-4------------------------------------------------------------------------------------------------
hosts = {
    "alias1": "host1.example.com",
    "alias2": "host2.example.com",
    "alias3": "host3.example.com"
}
print(hosts.items())
alias = input("Enter alias name: ")
if alias in hosts:
    hosts[alias] = "127.0.0.1"
else:
    print("Alias not found")
print(hosts.items())
#a3-5---------------------------------------------------------------------------------------------
Subject = ["python", "ruby", "perl", "java", "oracle"]
OS = ["OL5", "OL6", "OL7"]
Course = {}
Course["Subject"] = Subject
Course["OS"] = OS
print(Course.items())
#a3-6--------------------------------------------------------------------------------------------
conf = {
    "f1": "/etc/passwd",
    "f2": "/etc/group",
    "f3": "/etc/sysconfig",
    "f4": None
}
print("Size:", len(conf))
conf["f5"] = "/etc/pam.d"
for key in conf.keys():
    print(key, conf.get(key))
#a3-7------------------------------------------------------------------------------------------
student = {}
student.setdefault("name", "Ram")
student.setdefault("ID", 101)
student.setdefault("dept", "CS")
student.setdefault("DOB", "2005")
for key in student.keys():
    print(key, student.get(key))
print(student.items())
#a3-8----------------------------------------------------------------------------------------
Proc = {
    'pid': 12,
    'fs': '/proc',
    'user': 'root',
    'sh': '/bin/bash'
}
Proc.pop('fs')
Proc.pop('sh')
del Proc['pid']
del Proc['user']
print(Proc)
Proc.popitem()
#a3-9------------------------------------------------------------------------------------------
#a Missing commas between dictionary elements.
#b ext4 is a value, not a key.
#a3-10----------------------------------------------------------------------------------------
#a use import os directly.
#b pop() requires a key.
#c setdefault() accepts one key and one default value at a time.
#a3-11--------------------------------------------------------------------------------------
action_model = {
    'request': {
        'operation': 'DeleteTags',
        'params': [{
            'target': 'Resources[0]',
            'source': 'identifier',
            'name': 'Id'
        }]
    }
}

# A. Structure type
print(type(action_model))

# B. Print name value
print(action_model['request']['params'][0]['name'])
#a3-12---------------------------------------------------------------------------------------------
Cloudwatch = {
    'AlarmName': "Web_Server_CPU_Utilization",
    'ComparisonOperator': 'GreaterThanThreshold',
    'EvaluationPeriods': 1,
    'MetricName': 'CPUUtilization',
    'Namespace': 'AWS/EC2',
    'Period': 60,
    'Statistic': 'Average',
    'Threshold': 70.0,
    'ActionsEnabled': False,
    'AlarmDescription': 'Alarm when server CPU exceeds 70%',
    'Dimensions': [
        {
            'Name': 'InstanceId',
            'Value': 'INSTANCE_ID'
        }
    ],
    'Unit': 'Seconds'
}

# a. Structure type
print(type(Cloudwatch))

# b. Display values
print(Cloudwatch['Namespace'])
print(Cloudwatch['Threshold'])

# c. Add Dimensions
Cloudwatch['Dimensions'].append({
    'Name1': 'InstanceID1',
    'Value1': 'InstanceID2'
})

# d. Modify Unit
Cloudwatch['Unit'] = 'Minits'
print(Cloudwatch)
#a3-13------------------------------------------------------------------------------------------
S = {
    "Version": "2012-10-17",
    "Statement": [{
        "Effect": "Allow",
        "Action": [
            "cloudwatch:Describe*",
            "ec2:Describe*",
            "ec2:RebootInstances",
            "ec2:StopInstances*",
            "ec2:TerminateInstances"
        ],
        "Resource": ["*"]
    }]
}
print(S['Statement'][0]['Action'])
#a3-14
namedtuple = (
    'ServiceContext',
    ['service_name', 'service_model',
     'service_waiter_model',
     'resource_json_definitions']
)

print(namedtuple[0])
print(namedtuple[1])
#a3-15----------------------------------------------------------------------------------------------------
name = "ResourceName"
fake_has = {
    'resource': {
        'type': name,
        'identifiers': []
    }
}

# a. Display identifiers
print(fake_has['resource']['identifiers'])

# b. Add new entry
fake_has['resource']['identifiers'].append({
    'target': 'Name2',
    'source': 'input'
})
print(fake_has)
#a3-16------------------------------------------------------------------------------------------
my_managed_policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "logs:CreateLogGroup",
            "Resource": "RESOURCE_ARN"
        },
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:DeleteItem",
                "dynamodb:GetItem",
                "dynamodb:PutItem",
                "dynamodb:Scan",
                "dynamodb:UpdateItem"
            ],
            "Resource": "RESOURCE_ARN"
        }
    ]
}

# a. Display each element
print(my_managed_policy.items())

# b. Insert new data
my_managed_policy['Statement'].append({
    "Effect": "Allow",
    "Action": "logs:CreateLogMembers",
    "Resource": [
        "RESOURCE_ARN",
        "RESOURCE_SAB",
        "RESOURCE_AB"
    ]
})

print(my_managed_policy)
#a3-17-----------------------------------------------------------------------------------
ResponseMetadata = {
    'RequestId': 'nnnnn-e323-nn-a9a3-254nnnn2c3b6',
    'RetryAttempts': 0,
    'HTTPHeaders': None,
    'transfer-encoding': 'chunked',
    'content-type': 'text/xml',
    'vary': 'Accept-Encoding',
    'server': 'AmazonEC2',
    'HTTPStatusCode': 200
}

# a. Display key and value
for k, v in ResponseMetadata.items():
    print(k, v)

# b. Assign value
ResponseMetadata['HTTPHeaders'] = 'Headers'

# c. Modify value
if ResponseMetadata.get('content-type'):
    ResponseMetadata['content-type'] = 'text/html'

# d. Display updated details
for k, v in ResponseMetadata.items():
    print(k, v)
#a3-18----------------------------------------------------------------------------------------------
stry = {
    'ad_': {'class': 'DBD::AnyData'},
    'ad2_': {'class': 'DBD::AnyData2'},
    'ado_': {'class': 'DBD::ADO'},
    'amzn_': {'class': 'DBD::Amazon'},
    'best_': {'class': 'DBD::BestWins'},
    'csv_': {'class': 'DBD::CSV'},
    'dbi_': {'class': 'DBI'},
    'dbm_': {'class': 'DBD::DBM'},
    'df_': {'class': 'DBD::DF'},
    'examplep_': {'class': 'DBD::ExampleP'}
}

# a. Add new DBD
stry['db2'] = {'class': 'DBD::DB2'}

# b. Display keys
print(stry.keys())
#a3-18-----------------------------------------------------------------------------------------------
stry = {
    'ad_': {'class': 'DBD::AnyData'},
    'ad2_': {'class': 'DBD::AnyData2'},
    'ado_': {'class': 'DBD::ADO'},
    'amzn_': {'class': 'DBD::Amazon'},
    'best_': {'class': 'DBD::BestWins'},
    'csv_': {'class': 'DBD::CSV'},
    'dbi_': {'class': 'DBI'},
    'dbm_': {'class': 'DBD::DBM'},
    'df_': {'class': 'DBD::DF'},
    'examplep_': {'class': 'DBD::ExampleP'}
}

# a. Add new DBD
stry['db2'] = {'class': 'DBD::DB2'}

# b. Display keys
print(stry.keys())
#a3-19-------------------------------------------------------------------------------------------------------
EXPORT_TAGS = {
    'sql_types': [
        'SQL_GUID',
        'SQL_WLONGVARCHAR',
        'SQL_WVARCHAR',
        'SQL_WCHAR',
        'SQL_BIGINT',
        'SQL_BIT',
        'SQL_TINYINT',
        'SQL_LONGVARBINARY',
        'SQL_VARBINARY',
        'SQL_BINARY'
    ]
}
for key, value in EXPORT_TAGS.items():
    print(key, value)
#a3-20-----------------------------------------------------------------------------------------------
EXPORT_TAGS = {
    "html2": {
        "h1": "header1",
        "h2": "header2"
    },

    "html3": {
        "cgi": "param"
    },

    "html5": {
        "https": "urllib2",
        "requests": "bs4"
    }
}
print(EXPORT_TAGS)
#a3-21-----------------------------------------------------------------------------------------------
emp = [
    "e123,ram,sales,pune,1000",
    "e132,kumar,prod,bglore,3433",
    "e456,arun,prod,chennai,2456",
    "e544,vijay,hr,mumbai,6500"
]
EMP = {}
for i in emp:
    data = i.split(',')
    EMP[data[0]] = [
        data[1],
        data[2],
        data[3],
        int(data[4])
    ]
print(EMP.items())
#a3-22-------------------------------------------------------------------------------------------------
OS = [
    "OL5", "RHL5", "OL6", "OL7",
    "RHL7", "DEB5", "OL6", "OL7", "RHL5"
]
os = {}
os['os'] = list(set(OS))
print(os)
