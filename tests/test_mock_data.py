import json
from pathlib import Path

import pytest

from sales_agent.mock_data import generate_mock_crm_data, save_mock_data


def test_generate_mock_crm_data():
    events = generate_mock_crm_data(num_events=10)
    
    assert len(events) == 10
    assert all('id' in event for event in events)
    assert all('timestamp' in event for event in events)
    assert all('customer_name' in event for event in events)
    assert all('company' in event for event in events)
    assert all('event_type' in event for event in events)
    assert all('details' in event for event in events)


def test_generate_mock_crm_data_event_types():
    events = generate_mock_crm_data(num_events=50)
    
    event_types = {event['event_type'] for event in events}
    expected_types = {'preference_change', 'meeting', 'purchase', 'inquiry', 'follow_up'}
    
    assert event_types == expected_types


def test_save_mock_data(tmp_path):
    test_file = tmp_path / "test_mock.json"
    
    filepath = save_mock_data(str(test_file), num_events=5)
    
    assert filepath.exists()
    
    with open(filepath) as f:
        data = json.load(f)
    
    assert len(data) == 5
    assert all('id' in event for event in data)


def test_preference_change_event_structure():
    events = generate_mock_crm_data(num_events=100)
    
    pref_events = [e for e in events if e['event_type'] == 'preference_change']
    
    for event in pref_events:
        assert 'previous_preference' in event['details']
        assert 'new_preference' in event['details']
        assert 'size' in event['details']
        assert 'reason' in event['details']


def test_purchase_event_structure():
    events = generate_mock_crm_data(num_events=100)
    
    purchase_events = [e for e in events if e['event_type'] == 'purchase']
    
    for event in purchase_events:
        assert 'product' in event['details']
        assert 'quantity' in event['details']
        assert 'size' in event['details']
        assert 'amount' in event['details']
