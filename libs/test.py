


import requests


def log():

    headers = {
        'Content-Type': 'application/json',

    }
    url ="https://api-innow-qa.innow.live/api/auth/signin"

    data = {"email":"qa1001@pitayagames.com","password":"12345678","deviceId":"127506190239432705","anchorId":None}
    res=requests.post(url,json=data)

    print(res.json())

    url ="https://api-innow-qa.innow.live/api/auth/session"
    headers["authorization"]="Bearer "+res.json().get("token")
    res=requests.get("https://api-innow-qa.innow.live/api/auth/session",headers=headers)
    headers["authorization"] = "Bearer " + res.json().get("token")
    meURL ="https://api-innow-qa.innow.live/api/user/me"

    print(res.json())

    # headers["authorization"] = "Bearer " + res.json().get("token")
    invitation_query_URL="https://api-innow-qa.innow.live/api/earning/invitation_query"
    res=requests.get(invitation_query_URL,headers=headers)
    print("---",res.json())




    #進入主頁

    url_list=["https://api-innow-qa.innow.live/api/earning/invitation_query",
    "https://api-innow-qa.innow.live/api/earning/query_tg_reward",
    "https://api-innow-qa.innow.live/api/earning/heartbeat_year_sign_query",
    "https://api-innow-qa.innow.live/api/earning/anchor_check",
    "https://api-innow-qa.innow.live/api/earning/invitation_share",
    "https://api-innow-qa.innow.live/api/earning/query",
    "https://api-innow-qa.innow.live/api/earning/rank_anchor_list",
    "https://api-innow-qa.innow.live/api/earning/query",
    "https://api-innow-qa.innow.live/api/earning/intimacy_display?anchorId=50474400957222912"] #anchorId 取rank_anchor_list接口返回值

    while url_list:
        res=requests.get(url_list.pop(),headers=headers)
        print(res.json())

    #日签到
    heartbeat_sign_url="https://api-innow-qa.innow.live/api/earning/heartbeat_sign"

    res=requests.post(heartbeat_sign_url,headers=headers)
    print(res.json())

    ad_url ="https://api-innow-qa.innow.live/api/earning/region_coin_query"

    res=requests.get(ad_url,headers=headers)
    print(res.json())

    intimacy_display_url="https://api-innow-qa.innow.live/api/earning/intimacy_display?anchorId=50474400957222912"
    res=requests.get(intimacy_display_url,headers=headers)
    print(res.json())

    query_url ="https://api-innow-qa.innow.live/api/earning/query"
    res=requests.get(query_url,headers=headers)
    print(res.json())


    #进入周签到
    heartbeat_week_sign_query_url="https://api-innow-qa.innow.live/api/earning/heartbeat_week_sign_query"
    res=requests.get(heartbeat_week_sign_query_url,headers=headers)
    print(res.json())

    #进入月签到
    heartbeat_month_acc_query_url="https://api-innow-qa.innow.live/api/earning/heartbeat_month_acc_query"
    res=requests.get(heartbeat_month_acc_query_url,headers=headers)
    print(res.json())

    heartbeat_month_sign_query_url="https://api-innow-qa.innow.live/api/earning/heartbeat_month_sign_query?month=202511"
    res=requests.get(heartbeat_month_sign_query_url,headers=headers)
    print(res.json())

    #进入年签到
    heartbeat_month_sign_query_url= "https://api-innow-qa.innow.live/api/earning/heartbeat_month_sign_query?month=202511"
    res=requests.get(heartbeat_month_sign_query_url,headers=headers)
    print(res.json())

    heartbeat_year_sign_query_url="https://api-innow-qa.innow.live/api/earning/heartbeat_year_sign_query"
    res=requests.get(heartbeat_year_sign_query_url,headers=headers)
    print(res.json())


    #进入约会页
    dating_sign_query_url="https://api-innow-qa.innow.live/api/earning/dating_sign_query"
    res=requests.get(dating_sign_query_url,headers=headers)
    print(res.json())
    fans_rank_query_url="https://api-innow-qa.innow.live/api/earning/fans_rank_query"
    res=requests.get(fans_rank_query_url,headers=headers)
    print(res.json())





log()