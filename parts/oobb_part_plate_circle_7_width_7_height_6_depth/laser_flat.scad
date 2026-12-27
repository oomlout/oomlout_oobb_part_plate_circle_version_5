$fn = 50;

union() {
	translate(v = [0, 0, 0]) {
		projection() {
			intersection() {
				translate(v = [-500, -500, 3.0]) {
					cube(size = [1000, 1000, 0.1]);
				}
				difference() {
					union() {
						cylinder(h = 6, r = 50.5);
						translate(v = [0, 0, 1.5]) {
							cylinder(h = 3.0, r = 52.0);
						}
						translate(v = [0, 0, 1.5]) {
							rotate_extrude(angle = 360) {
								translate(v = [50.5, 0, 0]) {
									circle(r = 1.5);
								}
							}
						}
						translate(v = [0, 0, 4.5]) {
							rotate_extrude(angle = 360) {
								translate(v = [50.5, 0, 0]) {
									circle(r = 1.5);
								}
							}
						}
					}
					union() {
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						cylinder(h = 6, r = 3.0);
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						cylinder(h = 6, r = 3.0);
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						cylinder(h = 6, r = 3.0);
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 3.0);
						}
						translate(v = [-45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						cylinder(h = 6, r = 1.5);
						translate(v = [0.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						cylinder(h = 6, r = 1.5);
						translate(v = [0.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [-7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						cylinder(h = 6, r = 1.5);
						translate(v = [0.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [0.0, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [7.5, 45.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [15.0, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [22.5, 37.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [30.0, 30.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 15.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [37.5, 22.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, -7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 0.0, 0]) {
							cylinder(h = 6, r = 1.5);
						}
						translate(v = [45.0, 7.5, 0]) {
							cylinder(h = 6, r = 1.5);
						}
					}
				}
			}
		}
	}
}
