package com.nextgen.interviewer.service;

import com.nextgen.JwtUtil;
import com.nextgen.interviewer.model.User;
import com.nextgen.interviewer.model.Candidate;
import com.nextgen.interviewer.model.Admin;
import com.nextgen.interviewer.model.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.Optional;


@Service
public class UserDashboardService {

    @Autowired
    private UserRepository userRepository;

    // 1. Users ka Registration (Student aur Admin dono ke liye)
    public User registerUser(User user) {
        Optional<User> existingUser = userRepository.findByEmail(user.getEmail());
        if (existingUser.isPresent()) {
            throw new RuntimeException("Email pehle se register hai!");
        }

        // Agar Candidate hai toh default streak aur readiness score set karo
        if (user instanceof Candidate) {
            ((Candidate) user).setStreak(0);
            ((Candidate) user).setReadinessScore(0);
        }

        return userRepository.save(user);
    }
    @Autowired
    private JwtUtil jwtUtil;
    public String loginUser(String email, String password) {
        Optional<User> userOpt = userRepository.findByEmail(email);

        // 1. Check karo user register hai ya nahi aur password sahi hai ya nahi
        if (userOpt.isPresent() && userOpt.get().getPassword().equals(password)) {
            User user = userOpt.get();
            // 2. Agar sahi hai, toh 7-days validity wala token generate karke return karo
            return jwtUtil.generateToken(user.getEmail(), user.getRole());
        }

        throw new RuntimeException("Galat Email ya Password!");
    }

    // 2. Student Dashboard - Fetch Profile & Progress
    public Optional<User> getUserById(Long id) {
        return userRepository.findById(id);
    }

    // 3. Student Dashboard - Progress Update (Streak & Score)
    public Candidate updateCandidateProgress(Long id, int newStreak, int newScore) {
        Optional<User> userOpt = userRepository.findById(id);
        if (userOpt.isPresent() && userOpt.get() instanceof Candidate) {
            Candidate candidate = (Candidate) userOpt.get();
            candidate.setStreak(newStreak);
            candidate.setReadinessScore(newScore);
            return userRepository.save(candidate);
        }
        throw new RuntimeException("Candidate nahi mila ya user student nahi hai!");
    }
}