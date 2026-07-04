def send_email_alert(incident, analysis):

    print("\n" + "=" * 60)
    print("📧 AI INCIDENT ALERT")
    print("=" * 60)

    print(f"Pod Name   : {incident['pod']}")
    print(f"Status     : {incident['status']}")
    print(f"CPU Usage  : {incident['cpu']}")
    print(f"Memory     : {incident['memory']}")

    print("\nAI Analysis")
    print("-" * 60)
    print(analysis)

    print("=" * 60)
    print("End of Alert")
    print("=" * 60 + "\n")