import ikpy
import numpy as np

# Define the robot arm parameters
dh_params = [
    [0, 0, 0, 0],  # Joint 1 (base rotation)
    [0, 0, 0.3, 0],  # Joint 2 (shoulder pitch)
    [0, 0, 0.2, 0],  # Joint 3 (shoulder roll)
    [0, 0, 0.4, 0],  # Joint 4 (elbow pitch)
    [0, 0, 0, 0],  # Joint 5 (wrist pitch)
    [0, 0, 0.1, 0]  # Joint 6 (wrist roll)
]

# Create an IK solver using the DH parameters
robot = ikpy.chain.Chain(dh_params)

# Define the desired end-effector pose (position and orientation)
target_pose = np.array([
    [0.5, 0, 0.8],  # Target position (x, y, z)
    [0, 0, 1, 0]  # Target orientation (quaternion)
])

# Solve the inverse kinematics problem
joint_angles = robot.inverse_kinematics(target_pose)

# Print the calculated joint angles
print("Joint angles:")
for i, angle in enumerate(joint_angles):
    print(f"Joint {i+1}: {angle:.2f} radians")
