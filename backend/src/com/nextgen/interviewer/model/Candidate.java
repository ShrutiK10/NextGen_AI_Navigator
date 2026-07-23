package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "candidates")
@PrimaryKeyJoinColumn(name = "user_id") // Base User table se connect karega
public class Candidate extends User {

    private int streak;

    @Column(name = "readiness_score")
    private int readinessScore;

    // Getters and Setters
    public int getStreak() { return streak; }
    public void setStreak(int streak) { this.streak = streak; }

    public int getReadinessScore() { return readinessScore; }
    public void setReadinessScore(int readinessScore) { this.readinessScore = readinessScore; }
}