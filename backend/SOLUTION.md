# MiniCRM Take-Home Assessment

**Candidate:** Hesbon Angwenyi  
**Position:** Full-Stack Developer  
**Submission Date:** 16th January 2026

---

## 1. Feature Implemented

I added **Deal Kanban stage persistence** to the MiniCRM application:

- Users can view deals in the **Deals page**
- Users can update the **stage** of a deal (`lead → qualified → proposal → negotiation → won → lost`)
- The stage updates are **persisted in the backend**
- Refreshing the page shows the updated stage correctly

This ensures the **sales pipeline is fully functional** and reflects real-time data.

---

## 2. Backend Implementation

- Models used: `Company`, `Deal`, `User`
- `Deal` model fields: `title`, `amount`, `stage`, `company`, `created_by`
- `DealViewSet` (Django REST Framework) handles CRUD for deals
- `dashboard_stats` API provides summary statistics
- Token-based authentication ensures secure API access
- Example of creating a test deal in Django shell:

```python
from django.contrib.auth.models import User
from tasks.models import Company, Deal

user = User.objects.first()
company = Company.objects.create(name="Demo Company", industry="Technology", created_by=user)
deal = Deal.objects.create(title="Test Deal", amount=10000, stage="lead", company=company, created_by=user)
