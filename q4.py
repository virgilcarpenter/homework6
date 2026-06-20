from graphics import *

def is_inside_button(click_point, rect):
    """
    Returns True if click_point is inside the boundaries of rect, 
    otherwise returns False.
    """
    # Get the bounding corners of the button rectangle
    p1 = rect.getP1()
    p2 = rect.getP2()
    
    # Take coordinates from the user's mouse click
    cx = click_point.getX()
    cy = click_point.getY()
    
    # Determine the boundaries
    xmin = min(p1.getX(), p2.getX())
    xmax = max(p1.getX(), p2.getX())
    ymin = min(p1.getY(), p2.getY())
    ymax = max(p1.getY(), p2.getY())
    
    # Check if the click coordinates fall within the rectangle 
    if xmin <= cx <= xmax and ymin <= cy <= ymax:
        return True
    else:
        return False

def main():
    win = GraphWin("Problem 4: Button Clicker", 400, 400)
    win.setCoords(0, 0, 10, 10)
    
    # Create and draw the rectangular button region
    button = Rectangle(Point(3, 4), Point(7, 6))
    button.setFill("lightgray")
    button.draw(win)
    
    button_text = Text(Point(5, 5), "Click Me!")
    button_text.setStyle("bold")
    button_text.draw(win)
    
    # Label to display the results of the click inside the window
    result_label = Text(Point(5, 2), "Click anywhere to start (10 attempts)")
    result_label.draw(win)
    
    # Loop 10 times
    for i in range(10):
        # Wait for the user's mouse click
        click = win.getMouse()
        
        # Pass the click and the rectangle to our helper function
        clicked_inside = is_inside_button(click, button)
        
        # Update the text inside the window based on the True/False
        if clicked_inside:
            result_label.setText(f"Click {i+1}/10: Button Clicked! (True)")
            button.setFill("lightgreen") # Visual feedback
        else:
            result_label.setText(f"Click {i+1}/10: Missed! (False)")
            button.setFill("lightsalmon") # Visual feedback

    # Wrap up after 10 loops
    result_label.setText("Finished 10 loops. Click again to exit.")
    win.getMouse()
    win.close()

if __name__ == "__main__":
    main()