import json

OUTPUT_PATH = "parsed.json"

def parse_activity_parts(parts):
    parsed = []

    for part in parts:
        delivery_type = part["deliveryType"]
        
        day = part["dayOfWeek"]
        start_time = part["startTime"]
        end_time = part["endTime"]
        
        try:
            location = part["locations"][0]["locationId"]
        except IndexError:
            location = None

        new_part = {
            "day": day,
            "start": start_time,
            "end": end_time,
            "location": location,
            "deliveryType": delivery_type
        }

        parsed.append(new_part)
        
    return parsed

def parse_activities(activities):
    parsed = []

    for activity in activities:
        activity_code = activity["activityCode"]
        seats = activity["seatsForStudent"]

        parts = parse_activity_parts(activity["parts"])

        new_activity = {
            "code": activity_code,
            "seats": seats,
            "sessions": parts
        }

        parsed.append(new_activity)

    return parsed

def parse(raw):
    r = []
    data = raw["data"]

    for d in data:
        activity_groups = d["actGroups"]
        course_name = d["description"]
        semester = d["semester"]

        for group in activity_groups:
            unit_code = group["unitCode"]
            activity_group_code = group["activityGroupCode"]
            activities = parse_activities(group["activities"])

            result = {
                "unitCode": unit_code,
                "course": course_name,
                "semester": semester,
                "activity": activity_group_code,
                "activities": activities
            }

            r.append(result)
            
    return r
        

def main():
    """Parse the raw JSON from mytimetable into a more useful object.
    """

    with open("raw.json", "r", encoding="utf-8") as file:
        raw = json.load(file)

    parsed = parse(raw)
    parsed.sort(key=lambda x: x["semester"])

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(parsed, file, indent=4)

if __name__ == "__main__":
    main()