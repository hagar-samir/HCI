# TUIO Menu Item to Cart Sequence

## Complete Sequence for Moving Items from Menu to Cart

### Step 1: Place TUIO Marker
- Place a TUIO fiducial marker (with printed pattern) on the table
- reacTIVision detects the marker and sends TUIO messages
- The system identifies which product the marker represents (based on fiducial_id)

### Step 2: Green Circle Appears
- When a TUIO marker is detected, a **green circle** appears on the circular menu
- The green circle is positioned based on the TUIO marker's **angle** (rotation)
- The green circle moves around the menu as you **rotate the physical TUIO marker**

### Step 3: Rotate TUIO Marker
- **Rotate the physical TUIO marker** to move the green circle around the menu
- The green circle follows the marker's rotation angle
- Keep rotating until the green circle is positioned over the **target product** you want

### Step 4: Open Your Hand
- **Open your hand** (all fingers extended) while the green circle is over your target product
- The system detects:
  - TUIO object is present
  - Green circle (indicator) is over the detected product
  - Your hand is open
- When all conditions are met, the item **bonds to your hand**

### Step 5: Item Bonds to Hand
- The menu **disappears**
- The item image appears and **follows your hand movement**
- You can see "Bonded to hand" text below the item
- The item moves wherever your hand moves

### Step 6: Move Hand to Cart
- **Move your hand** (with the bonded item) toward the **"DROP TO CART"** area
- The cart drop area is positioned below the menu circle
- Keep moving until your hand (and the item) enters the cart area

### Step 7: Item Reaches Cart
- When the item enters the cart drop area:
  - The item **unbonds** from your hand
  - A popup appears asking for **quantity**
  - Enter the quantity and click "Add"
  - The item is added to your cart
  - The **menu reappears** so you can select another item

### Step 8: Repeat or Checkout
- Repeat steps 1-7 to add more items
- When done, click **"Checkout"** button
- Review your order in the checkout popup
- Show **thumbs up** gesture to confirm the order
- Order is saved with an **Order ID**

## Visual Indicators

- **Green Circle**: Shows where the TUIO marker is pointing on the menu
- **Yellow Arrow**: Fixed at the top of the menu (indicates selection point)
- **"Bonded to hand"**: Text appears when item is following your hand
- **"DROP TO CART"**: Visible area below menu where you drop items

## Gestures Used

- **Open Hand**: Required to bond item to hand (Step 4)
- **Hand Movement**: Moves the bonded item (Step 6)
- **Thumbs Up**: Confirms checkout order (Step 8)

## Important Notes

- The menu items **do NOT spin** - only the green circle moves
- The green circle position is controlled by **rotating the physical TUIO marker**
- You must have your hand **open** when the green circle is over the target item
- The item will only bond when the green circle is exactly over the detected product


