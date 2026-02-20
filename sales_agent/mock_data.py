import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any


def generate_mock_crm_data(num_events: int = 100) -> list[dict[str, Any]]:
    customers = [
        {"name": "Jess", "company": "TechCorp"},
        {"name": "Mike", "company": "DataInc"},
        {"name": "Sarah", "company": "CloudSys"},
        {"name": "Tom", "company": "AILabs"},
        {"name": "Emma", "company": "DevOps Co"},
    ]
    
    products = ["Nike Air Max", "Adidas Ultraboost", "Puma RS-X", "Reebok Classic", "New Balance 990"]
    sizes = [38, 39, 40, 41, 42, 43, 44]
    event_types = ["preference_change", "meeting", "purchase", "inquiry", "follow_up"]
    
    events = []
    base_date = datetime.now() - timedelta(days=90)
    
    for i in range(num_events):
        customer = customers[i % len(customers)]
        event_date = base_date + timedelta(days=i % 90, hours=i % 24)
        
        event_type = event_types[i % len(event_types)]
        
        event = {
            "id": f"event_{i+1}",
            "timestamp": event_date.isoformat(),
            "customer_name": customer["name"],
            "company": customer["company"],
            "event_type": event_type,
        }
        
        if event_type == "preference_change":
            event["details"] = {
                "previous_preference": products[(i-1) % len(products)],
                "new_preference": products[i % len(products)],
                "size": sizes[i % len(sizes)],
                "reason": "Style preference updated"
            }
        elif event_type == "meeting":
            event["details"] = {
                "duration_minutes": 30 + (i % 60),
                "topics": ["Product demo", "Pricing discussion"],
                "outcome": "Positive" if i % 3 == 0 else "Follow-up needed"
            }
        elif event_type == "purchase":
            event["details"] = {
                "product": products[i % len(products)],
                "quantity": 1 + (i % 5),
                "size": sizes[i % len(sizes)],
                "amount": 100 + (i % 200)
            }
        elif event_type == "inquiry":
            event["details"] = {
                "question": f"Inquiry about {products[i % len(products)]}",
                "response_time_hours": 2 + (i % 10)
            }
        else:
            event["details"] = {
                "action": "Email sent",
                "response_received": i % 2 == 0
            }
        
        events.append(event)
    
    return events


def save_mock_data(filename: str = "mock_data.json", num_events: int = 100) -> Path:
    events = generate_mock_crm_data(num_events)
    filepath = Path(filename)
    
    with open(filepath, 'w') as f:
        json.dump(events, f, indent=2)
    
    return filepath


if __name__ == "__main__":
    filepath = save_mock_data()
    print(f"Generated mock data: {filepath}")
