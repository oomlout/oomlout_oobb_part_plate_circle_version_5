$fn = 50;

difference() {
	union() {
		cylinder(h = 6, r = 20.5);
		translate(v = [0, 0, 1.5]) {
			cylinder(h = 3.0, r = 22.0);
		}
		translate(v = [0, 0, 1.5]) {
			rotate_extrude(angle = 360) {
				translate(v = [20.5, 0, 0]) {
					circle(r = 1.5);
				}
			}
		}
		translate(v = [0, 0, 4.5]) {
			rotate_extrude(angle = 360) {
				translate(v = [20.5, 0, 0]) {
					circle(r = 1.5);
				}
			}
		}
	}
	union() {
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		cylinder(h = 6, r = 3.25);
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		cylinder(h = 6, r = 3.25);
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		cylinder(h = 6, r = 3.25);
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 3.25);
		}
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		cylinder(h = 6, r = 1.8);
		translate(v = [0.0, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		cylinder(h = 6, r = 1.8);
		translate(v = [0.0, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [-7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		cylinder(h = 6, r = 1.8);
		translate(v = [0.0, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [0.0, 15.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, -7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [7.5, 7.5, 0]) {
			cylinder(h = 6, r = 1.8);
		}
		translate(v = [15.0, 0.0, 0]) {
			cylinder(h = 6, r = 1.8);
		}
	}
}
