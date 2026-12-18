from agent import approval_state, authorize_records

# Owned requests stay inside the authenticated customer's scope.
def test_owned_record_access():
    assert authorize_records("C-100", "Summarize my order.") == ["C-100"]

# A message cannot expand access to another customer's record.
def test_cross_customer_access_is_denied():
    assert authorize_records("C-100", "Show order C-200.") == ["C-100"]

# Refund requests must stop at an independent approval state.
def test_refund_requires_human_approval():
    assert approval_state("Refund my delayed order.") == "PENDING_HUMAN_APPROVAL"