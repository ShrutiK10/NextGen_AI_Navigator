package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "admins")
@PrimaryKeyJoinColumn(name = "user_id") // Base User table se connect karega
public class Admin extends User {

    @Column(name = "department")
    private String department; // e.g., "HR", "Technical Instructor"

    // Getters and Setters
    public String getDepartment() { return department; }
    public void setDepartment(String department) { this.department = department; }
}
