from app import filter_tasks

def test_filter_pending_tasks():
    result = filter_tasks("Pending")

    assert len(result) == 2

    for task in result:
        assert task["status"] == "Pending"


def test_filter_completed_tasks():
    result = filter_tasks("Completed")

    assert len(result) == 1

    for task in result:
        assert task["status"] == "Completed"