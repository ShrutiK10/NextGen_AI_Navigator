package com.nextgen.interviewer.model;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface UserProgressRepository extends JpaRepository<UserProgress, Long> {
    Optional<UserProgress> findByUserIdAndQuestionId(Long userId, Long questionId);
}
