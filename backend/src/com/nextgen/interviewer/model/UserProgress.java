package com.nextgen.interviewer.model;

import jakarta.persistence.*;
import java.time.LocalDate;

@Entity
@Table(name = "user_progress")
public class UserProgress {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long userId;
    private Long questionId;
    private boolean completed;
    private LocalDate completionDate;

    public UserProgress() {}

    public UserProgress(Long userId, Long questionId, boolean completed, LocalDate completionDate) {
        this.userId = userId;
        this.questionId = questionId;
        this.completed = completed;
        this.completionDate = completionDate;
    }

    // Getters and Setters
    public Long getId() { return id; }
    public Long getUserId() { return userId; }
    public Long getQuestionId() { return questionId; }
    public boolean isCompleted() { return completed; }
    public void setCompleted(boolean completed) { this.completed = completed; }
    public LocalDate getCompletionDate() { return completionDate; }
    public void setCompletionDate(LocalDate completionDate) { this.completionDate = completionDate; }
}
