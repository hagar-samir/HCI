# Smart Supermarket HCI Application - Scenarios

## I. Customer Shopping Flow

1. User opens the application on their device
2. User positions themselves in front of the camera ensuring their face is fully visible
3. System displays login screen with three options: Sign Up, Sign In (Customer), Sign In (Admin)
4. User selects "Sign In (Customer)" using hand tracking pointer
5. Camera recognizes the user's face and authenticates using face recognition
6. System displays welcome message and automatically dismisses after 2 seconds
7. User navigates the product catalog using hand tracking pointer
8. User selects products by placing TUIO fiducial markers in front of the camera and holding for 2 seconds
9. System detects the product and adds it to the cart
10. User views cart by performing thumbs up gesture for 2 seconds
11. User adjusts quantity by showing 1-8 fingers and holding for 2 seconds
12. User checks out by holding thumbs up for 2 seconds while in cart mode
13. System displays receipt and order confirmation
14. User clicks "Order Again" button using hand tracking pointer to repeat previous order
15. User logs out automatically if face is not detected for 5 seconds

## II. Admin Product Management Flow

1. Admin selects "Sign In (Admin)" from login screen using hand tracking pointer
2. Camera recognizes admin's face and authenticates
3. System displays admin panel with navigation tabs: Products, Analytics, Customers, Heatmaps, CRUD
4. Admin navigates to CRUD tab using hand tracking pointer
5. Admin selects "ADD" option from menu using hand gestures
6. Admin places product with TUIO fiducial marker in front of camera
7. System detects product and captures image
8. Admin enters product name using gaze keyboard (holding on letters for 2 seconds)
9. Admin confirms name by holding thumbs up for 2 seconds
10. System displays price numpad (1-10)
11. Admin selects price by holding hand on number for 2 seconds
12. Admin confirms price by holding thumbs up for 2 seconds
13. System prompts for quantity using finger counting (1-8 fingers)
14. Admin shows quantity and holds for 2 seconds
15. System prompts for gender selection (1=Unisex, 2=Male, 3=Female)
16. Admin shows gender selection and holds for 2 seconds
17. System creates product and displays success message (auto-dismisses after 2 seconds)
18. Admin can update product quantity by selecting UPDATE mode
19. Admin shows product TUIO marker and holds for 2 seconds
20. Admin shows new quantity using finger counting and holds for 2 seconds
21. System updates product and displays success message
22. Admin can delete products by selecting DELETE mode
23. Admin shows product TUIO marker and holds for 2 seconds
24. Admin confirms deletion with thumbs up gesture
25. System deletes product and displays success message

## III. User Registration Flow

1. User selects "Sign Up" from login screen using hand tracking pointer
2. System displays registration form
3. User enters username using gaze keyboard (pupil gaze tracking)
4. User holds gaze on each letter for 2 seconds to type
5. User enters password using gaze keyboard
6. User selects gender using radio buttons with hand tracking pointer
7. User clicks "Sign Up" button using hand tracking pointer
8. System captures user's face for authentication
9. System creates account and displays success message
10. User is redirected to login screen

## IV. Heatmap Analysis Flow (Admin)

1. Admin navigates to "Heatmaps" tab using hand tracking pointer
2. System displays list of users as vertical radio buttons
3. Admin selects a user by clicking their radio button
4. System automatically opens heatmap in fullscreen mode
5. Admin views gaze heatmap overlay on user's UI screenshot
6. Admin can see where user looked during shopping session
7. Admin clicks "Close" button to exit fullscreen view
8. Admin can select different user to view their heatmap

---

## II. Requirements Table

| People | Activity | Context | Technology |
|--------|----------|---------|------------|
| **Profession:** Customer / Admin<br>**Age:** All ages | • Starts shopping session<br>• Selecting products<br>• Managing cart<br>• Checking out<br>• Viewing analytics | Shopping space with sufficient lighting for camera tracking | Camera, Computer/Device, TUIO fiducial markers |
| **Profession:** Admin<br>**Age:** All ages | • Managing products (CRUD)<br>• Viewing analytics<br>• Analyzing customer heatmaps<br>• Monitoring system | Admin workspace with camera and display | Camera, Computer/Device, TUIO fiducial markers |
| **Profession:** Customer<br>**Age:** All ages | • Registering account<br>• Signing in<br>• Browsing products<br>• Adding to cart | Well-lit area for face recognition and hand tracking | Camera, Computer/Device |

---

## III. Persona and Attributes Table

| Persona | Change difficulty level based on form feedback results |
|---------|------------------------------------------------------|
| **Customer:**<br>• Uses system to shop for products<br>• Selects items using hand gestures and TUIO markers<br>• Manages cart with finger counting<br>• Expects smooth gesture recognition | • System adjusts gesture sensitivity based on user's hand tracking accuracy<br>• Provides visual feedback (pointer) for better interaction<br>• Auto-dismisses popups for faster workflow |
| **Admin:**<br>• Manages product inventory<br>• Monitors customer analytics<br>• Views gaze heatmaps<br>• Ensures system functionality | • System provides detailed feedback for product operations<br>• Shows success/error messages with auto-dismiss<br>• Offers multiple input methods (gaze keyboard, finger counting, gestures) |

| Physical attributes | |
|---------------------|-|
| • User must have visible face for authentication<br>• User must have at least one hand visible for tracking<br>• User must be within camera range (recommended 1-3 meters)<br>• User must have ability to perform hand gestures | |

| Mental model | |
|--------------|-|
| **Customer expects:**<br>• Hand pointer to appear when hand is detected<br>• Products to be added when TUIO marker is held for 2 seconds<br>• Cart to open when thumbs up is held for 2 seconds<br>• Quantity to change when showing fingers and holding for 2 seconds<br>• Auto-logout if face is not detected for 5 seconds | |
| **Admin expects:**<br>• All buttons to be clickable with hand tracking<br>• Product creation workflow to guide through name, price, quantity, gender<br>• Success messages to auto-dismiss<br>• Heatmap to open automatically when user is selected | |

---

## IV. System Interaction Patterns

| Interaction Type | Method | Duration | Feedback |
|------------------|--------|----------|----------|
| Button Click | Hand pointer hover | 0.5 seconds | Pointer follows hand, button highlights |
| Letter Input (Gaze) | Pupil gaze on letter | 2 seconds | Progress indicator, letter typed |
| Letter Input (Hand) | Hand pointer on letter | 2 seconds | Button highlights, letter typed |
| Number Selection | Hand pointer on numpad | 2 seconds | Button highlights, number selected |
| Price Confirmation | Thumbs up gesture | 2 seconds | Price confirmed, proceed to next step |
| Quantity Input | Finger counting (1-8) | 2 seconds | Quantity displayed, confirmed |
| Gender Selection | Finger counting (1-3) | 2 seconds | Gender displayed, confirmed |
| Product Selection | TUIO marker hold | 2 seconds | Product detected, added to cart |
| Cart Access | Thumbs up in shopping mode | 2 seconds | Cart opens |
| Checkout | Thumbs up in cart mode | 2 seconds | Checkout process starts |
| Face Authentication | Face detection | Continuous | Face recognized, authenticated |
| Auto Logout | No face detected | 5 seconds | User logged out automatically |

---

## V. Error Handling and Edge Cases

| Scenario | System Response |
|----------|----------------|
| Hand not detected | Pointer disappears, no interaction possible |
| Face not detected during session | Auto-logout after 5 seconds |
| Invalid product selection | System ignores, no action taken |
| Price not selected (0) | System prevents confirmation, requires valid selection |
| Quantity out of range | System ignores, waits for valid input (1-8) |
| TUIO marker not detected | System waits, no product added |
| Gaze calibration incomplete | System uses fallback tracking method |
| Camera connection lost | System displays error, attempts reconnection |

---

## VI. Success Criteria

| Feature | Success Indicator |
|---------|-------------------|
| Hand Tracking | Pointer accurately follows index finger tip |
| Face Recognition | User authenticated within 2 seconds |
| Product Selection | Product added to cart within 2 seconds of TUIO detection |
| Cart Management | Quantity updated correctly with finger counting |
| Product Creation | All fields (name, price, quantity, gender) captured successfully |
| Heatmap Viewing | Fullscreen heatmap opens automatically on user selection |
| Auto-dismiss Popups | All success messages disappear after 2 seconds |
| Gesture Recognition | All gestures (thumbs up, finger counting) recognized accurately |

---

## VII. Evaluation Experiment Flow

1. **Pre-Experiment Setup:**
   - Researcher prepares the evaluation environment with proper lighting
   - Camera is positioned to capture user's full face and hands
   - TUIO fiducial markers are prepared and tested
   - System is initialized and all features are verified

2. **Participant Introduction:**
   - Researcher explains the smart supermarket HCI system to participant
   - Participant is informed about hand tracking, gaze tracking, and TUIO markers
   - Participant is shown how to perform basic gestures (thumbs up, finger counting)
   - Participant is given time to practice gestures

3. **Experiment Session Start:**
   - Participant signs up or signs in to the system
   - System begins logging all user actions to `experiment_logs` table
   - System starts tracking gaze data (pupil-based) to `gaze_data.csv`
   - System initializes trajectory classification tracking

4. **Shopping Task Execution:**
   - Participant browses product catalog using hand tracking pointer
   - Participant selects 5-10 products using TUIO markers (holding for 2 seconds each)
   - Participant manages cart using thumbs up gesture
   - Participant adjusts quantities using finger counting (1-8 fingers)
   - Participant completes checkout process
   - System logs all actions: product_selection, cart_access, quantity_change, checkout

5. **Admin Task Execution (if applicable):**
   - Participant (as admin) creates a new product
   - Participant enters product name using gaze keyboard
   - Participant sets price using numpad (1-10)
   - Participant sets quantity using finger counting
   - Participant selects gender using finger counting
   - System logs all CRUD actions: product_create, product_update, product_delete

6. **Gaze Tracking Data Collection:**
   - System continuously tracks pupil-based gaze coordinates
   - Gaze data is logged only when `pupils_located=True` (accurate eye tracking)
   - Gaze points are recorded with timestamp, username, x, y coordinates, and nearest SKU
   - Data is stored in `gaze_data.csv` for heatmap generation

7. **Trajectory Classification:**
   - System classifies user movements as: Skeleton (hand), Object (TUIO), or Laser (gaze)
   - Trajectories are logged with start/end coordinates, duration, and point count
   - Data is stored in `trajectories` table for analysis

8. **Emotion Detection:**
   - System monitors facial expressions during interaction
   - Detected emotions are logged to `customer_emotions` table
   - Emotions tracked: happy, sad, angry, surprised, neutral

9. **Feedback Collection:**
   - After completing tasks, participant provides feedback
   - Participant rates system on scale of 1-5
   - Participant provides written comments about experience
   - Feedback is stored in `feedback` table with username, rating, comments, timestamp

10. **Session Completion:**
    - System generates UI screenshot for heatmap background
    - All experiment data is finalized and committed to database
    - Participant logs out or system auto-logs out after 5 seconds of no face detection

---

## VIII. Results Collection and Analysis

### A. Data Collection Points

| Data Type | Source | Storage Location | Purpose |
|-----------|--------|-----------------|---------|
| **Experiment Actions** | User interactions | `experiment_logs` table | Track all user actions (product_selection, cart_access, checkout, etc.) |
| **Gaze Tracking** | Pupil-based eye tracking | `gaze_data.csv` | Generate heatmaps showing where users looked |
| **Trajectory Data** | Hand/Object/Gaze movements | `trajectories` table | Classify and analyze movement patterns |
| **Facial Expressions** | Face detection | `customer_emotions` table | Monitor user emotional responses |
| **User Feedback** | Post-experiment survey | `feedback` table | Collect subjective ratings and comments |
| **UI Screenshots** | Screen capture | `data/ui_screenshots/` | Background for heatmap visualization |
| **Product Interactions** | TUIO detection | Database product records | Track which products were selected |

### B. Results Writing Process

1. **Generate Experiment Results:**
   - System calls `write_evaluation_results(db, username, out_path)`
   - Function queries `experiment_logs` table for all actions
   - Results are grouped by action type with counts and timestamps
   - Output file: `data/evaluation_results.txt`

2. **Calculate Statistics:**
   - **Action Frequency:** Count of each action type (product_selection, cart_access, etc.)
   - **Time Analysis:** First and last occurrence timestamps for each action
   - **Feedback Statistics:** Average rating, rating range, total feedback entries
   - **Gaze Statistics:** Total gaze points, gaze distribution, heatmap density

3. **Generate Heatmaps:**
   - System calls `heatmap(username=username)` for user-specific heatmap
   - Gaze data from CSV is processed and overlaid on UI screenshot
   - Heatmap shows gaze concentration areas (hot spots)
   - Output: `data/heatmap.png` or user-specific heatmap file

4. **Trajectory Analysis:**
   - System analyzes trajectory data from `trajectories` table
   - Classifies trajectories by type: Skeleton (hand), Object (TUIO), Laser (gaze)
   - Calculates movement patterns, duration, and distance metrics

5. **Emotion Analysis:**
   - System queries `customer_emotions` table
   - Calculates emotion frequency and distribution
   - Correlates emotions with specific actions or time periods

6. **Feedback Analysis:**
   - System calculates average rating from `feedback` table
   - Analyzes written comments for common themes
   - Identifies positive and negative feedback patterns

### C. Results Output Format

**Evaluation Results File Structure:**
```
============================================================
EVALUATION EXPERIMENT RESULTS
============================================================

User: [username]

Experiment Actions:
------------------------------------------------------------
Action: product_selection
  Count: 8
  First occurrence: 2026-02-XX XX:XX:XX
  Last occurrence: 2026-02-XX XX:XX:XX

Action: cart_access
  Count: 2
  First occurrence: 2026-02-XX XX:XX:XX
  Last occurrence: 2026-02-XX XX:XX:XX

Action: checkout
  Count: 1
  First occurrence: 2026-02-XX XX:XX:XX
  Last occurrence: 2026-02-XX XX:XX:XX

Feedback Statistics:
------------------------------------------------------------
Total feedback entries: 15
Average rating: 4.2/5.0
Rating range: 3 - 5

============================================================
Generated: 2026-02-XX XX:XX:XX
```

### D. Metrics and Measurements

| Metric | Measurement Method | Success Criteria |
|--------|-------------------|------------------|
| **Task Completion Rate** | Count of completed actions vs. attempted | >90% successful task completion |
| **Gesture Recognition Accuracy** | Correct gesture recognition / Total gestures | >95% accuracy |
| **Face Recognition Speed** | Time from face detection to authentication | <2 seconds |
| **TUIO Detection Rate** | Successful product selections / Total attempts | >90% detection rate |
| **Gaze Tracking Accuracy** | Valid gaze points / Total frames | >80% valid gaze data |
| **User Satisfaction** | Average feedback rating | >4.0/5.0 |
| **System Response Time** | Time from gesture to system response | <0.5 seconds for button clicks, <2 seconds for gestures |
| **Error Rate** | Failed actions / Total actions | <5% error rate |

### E. Evaluation Feedback Collection

1. **Post-Experiment Survey:**
   - Participant rates system usability (1-5 scale)
   - Participant provides written feedback on:
     - Ease of use
     - Gesture recognition accuracy
     - System responsiveness
     - Overall satisfaction
     - Suggestions for improvement

2. **Feedback Storage:**
   - Rating and comments stored in `feedback` table
   - Linked to username and timestamp
   - Used for system improvement and analysis

3. **Feedback Analysis:**
   - Calculate average rating across all participants
   - Identify common positive and negative themes
   - Generate feedback statistics for reporting

---

## IX. Evaluation Criteria Alignment

| Grading Criteria Item | Implementation in System | Evidence |
|----------------------|-------------------------|----------|
| **Tangible User Interface (TUIO) and Circular Menu** | TUIO fiducial markers for product selection, circular menu for navigation | Product selection via TUIO markers, menu navigation |
| **Object Tracking** | TUIO marker detection and tracking, product object detection | Real-time TUIO tracking, product image matching |
| **CRUD Content based on context** | Admin panel with full CRUD operations (Create, Read, Update, Delete) | Product management with context-aware workflows |
| **Applying context awareness service** | Context-aware product recommendations, user behavior analysis | Trajectory classification, emotion tracking, gaze analysis |
| **Classifying trajectories** | Skeleton (hand), Object (TUIO), Laser (gaze) trajectory classification | Trajectory logging and classification system |
| **Face Identification** | Face recognition for authentication, face matching | Face detection and authentication system |
| **Facial Expressions monitor** | Real-time emotion detection and logging | Customer emotions table, emotion tracking |
| **Gaze Tracking reports or hits** | Pupil-based gaze tracking with heatmap generation | Gaze CSV logging, heatmap visualization |
| **Evaluation Experiment** | Comprehensive experiment logging and data collection | Experiment logs, feedback collection |
| **Writing Results** | Automated results generation and reporting | `write_evaluation_results()` function, results file |
| **Evaluation Feedback** | Post-experiment feedback collection and analysis | Feedback table, rating system, comment analysis |
| **Bonus enrich idea** | Hand tracking pointer, auto-dismiss popups, gesture-based input | Enhanced UX features beyond basic requirements |

