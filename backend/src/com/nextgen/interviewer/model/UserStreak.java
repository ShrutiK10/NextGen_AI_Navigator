package com.nextgen.interviewer.model;

import jakarta.persistence.*;
import java.time.LocalDate;

@Entity
@Table(name = "user_streaks")
public class UserStreak {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long userId;
    private int currentStreak;
    private LocalDate lastSolveDate;

    public UserStreak() {}

    public UserStreak(Long userId, int currentStreak, LocalDate lastSolveDate) {
        this.userId = userId;
        this.currentStreak = currentStreak;
        this.lastSolveDate = lastSolveDate;
    }

    // Getters and Setters
    public Long getId() { return id; }
    public Long getUserId() { return userId; }
    public int getCurrentStreak() { return currentStreak; }
    public void setCurrentStreak(int currentStreak) { this.currentStreak = currentStreak; }
    public LocalDate getLastSolveDate() { return lastSolveDate; }
    public void setLastSolveDate(LocalDate lastSolveDate) { this.lastSolveDate = lastSolveDate; }
}