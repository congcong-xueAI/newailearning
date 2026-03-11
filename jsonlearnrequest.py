#联网获取json数据
"""

"""
import requests
import json
requests.get('https://apis.tianapi.com/guonei/index?'
             'key=1b7ceeff51e074330b23bb5233da0d90&num=20')
#两种写法
respon=requests.get(url='https://apis.tianapi.com/guonei/index',
             params={'key':'1b7ceeff51e074330b23bb5233da0d90','num':20})
data = json.loads(respon.text)
for new in data['result']['newslist']:
    print(new['title'])