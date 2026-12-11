\# Module 2: Role-Based Authorization \& User Management



\## 1. Introduction



Module 2 of DevFlow implements user management and role-based authorization to ensure that users can access only the resources and operations permitted by their assigned roles.



The module builds upon the authentication functionality implemented in Module 1.



It provides profile management, password management, user retrieval and administrative user management.



\## 2. Objectives



\- Implement role-based access control (RBAC).

\- Restrict access to protected endpoints.

\- Allow users to view and update their profiles.

\- Implement secure password changes.

\- Allow administrators to manage registered users.

\- Support user deactivation without permanently deleting records.



\## 3. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Backend programming |

| FastAPI | REST API development |

| PostgreSQL | Database management |

| SQLAlchemy | ORM and database operations |

| Pydantic | Request and response validation |

| JWT | Token-based authentication |

| Passlib | Password hashing and verification |



\## 4. User Roles



DevFlow implements three user roles:



| Role | Permissions |

|---|---|

| Admin | Manage users and access administrative endpoints |

| Manager | Reserved for project and team management operations |

| Employee | Access personal profile and permitted employee operations |



The authorization system checks the user's role before allowing access to restricted endpoints.



\## 5. Functional Components



\### 5.1 User Authentication and Authorization



\- Validates JWT access tokens.

\- Identifies the currently authenticated user.

\- Checks whether the account is active.

\- Verifies user roles before granting access.



\### 5.2 Profile Management



Users can:

\- View their own profile.

\- Update their full name.

\- Update their email address.



\### 5.3 Password Management



Users can:

\- Change their existing password.

\- Verify their current password before changing it.

\- Set a new password with minimum length validation.



Passwords are stored as secure hashes rather than plain text.



\### 5.4 Administrative User Management



Administrators can:

\- Retrieve all registered users.

\- Retrieve individual users using their IDs.

\- Deactivate user accounts.



\### 5.5 Soft Deletion



DevFlow uses soft deletion for user deactivation.



Instead of permanently deleting a user record, the system updates the `is\_active` field to `False`.



This preserves user information in the database while preventing the deactivated user from logging in.



\## 6. API Endpoints



| HTTP Method | Endpoint | Description | Access |

|---|---|---|---|

| GET | /users/me | Retrieve own profile | Authenticated users |

| PUT | /users/me | Update own profile | Authenticated users |

| PUT | /users/me/password | Change password | Authenticated users |

| GET | /users/ | Retrieve all users | Admin |

| GET | /users/{user\_id} | Retrieve user by ID | Admin |

| DELETE | /users/{user\_id} | Deactivate user | Admin |



\## 7. Database Design



The module uses the `users` table in PostgreSQL.



Important attributes include:



| Attribute | Data Type | Description |

|---|---|---|

| id | Integer | Unique user identifier |

| full\_name | String | User's full name |

| email | String | Unique email address |

| hashed\_password | String | Hashed password |

| role | String | Assigned user role |

| is\_active | Boolean | Account activation status |

| created\_at | DateTime | Account creation timestamp |

| updated\_at | DateTime | Last update timestamp |



\## 8. Security Implementation



The following security mechanisms are implemented:



1\. JWT-based authentication.

2\. Password hashing and verification.

3\. Role-based authorization.

4\. Active account verification.

5\. Email validation.

6\. Password length validation.

7\. Administrative endpoint protection.



\## 9. Testing and Verification



The following scenarios were verified during development:



| Test Scenario | Expected Result | Status |

|---|---|---|

| User login | Successful authentication | Passed |

| Retrieve own profile | 200 OK | Passed |

| Employee accesses admin endpoint | 403 Forbidden | Passed |

| Admin accesses admin endpoint | 200 OK | Passed |

| Update profile | Successful update | Passed |

| Change password | Successful password update | Passed |

| Deactivate user | Account marked inactive | Passed |

| Login using restored password | Successful authentication | Passed |



\## 10. Conclusion



Module 2 successfully implements user management and role-based authorization in DevFlow.



It establishes a secure foundation for managing users and controlling access to application resources.



The authentication and authorization mechanisms developed in this module will be reused in subsequent modules, particularly project management and team collaboration.
